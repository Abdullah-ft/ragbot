from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, ToolMessage
from tools import calculator, knowledge_search
load_dotenv()

LLM_MODEL = "openai/gpt-oss-20b"

SYSTEM_PROMPT = """You are RAGBot, an assistant for feature engineering and EDA.

- For ANY math, call the calculator tool.
- For questions about feature engineering / EDA / the document, call knowledge_search.
- If knowledge_search finds nothing, say: "I could not find this in the provided document."
- For greetings or questions about what you can do, answer directly.
- For unrelated general-knowledge questions, politely say you only help with the document and math.
"""

TOOLS = [calculator, knowledge_search]
TOOL_MAP = {t.name: t for t in TOOLS}  # name -> tool, used to execute calls

_llm = ChatGroq(model=LLM_MODEL, temperature=0)
_llm_with_tools = _llm.bind_tools(TOOLS)  # model can now REQUEST tools


def run_agent(question: str):
    """Send question to GPT-OSS with tools bound.
    Returns the AIMessage (has .content and .tool_calls). Does NOT execute tools yet."""
    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=question),
    ]
    return _llm_with_tools.invoke(messages)

def run_agent_loop(question: str, history=None, max_steps: int = 5) -> dict:
    """Full loop: ask -> tool calls -> execute -> ToolMessage -> final answer.
    history (optional) = [{'role': 'user'|'assistant', 'content': str}, ...]
    Returns {'answer': str, 'tools_used': [{'name', 'args', 'result'}, ...]}"""

    messages = [SystemMessage(content=SYSTEM_PROMPT)]
    for m in (history or [])[-6:]:
        if m["role"] == "user":
            messages.append(HumanMessage(content=m["content"]))
        else:
            messages.append(AIMessage(content=m["content"]))
    messages.append(HumanMessage(content=question))

    tools_used = []

    for _ in range(max_steps):
        ai = _llm_with_tools.invoke(messages)
        messages.append(ai)  # must keep AI msg that holds the tool_calls

        # no tool requested -> this is the final answer
        if not ai.tool_calls:
            return {"answer": ai.content, "tools_used": tools_used}

        # one or many tool calls
        for tc in ai.tool_calls:
            tool_fn = TOOL_MAP.get(tc["name"])
            if tool_fn is None:
                result = f"Error: unknown tool '{tc['name']}'."
            else:
                try:
                    result = tool_fn.invoke(tc["args"])
                except Exception as e:  # tool failed -> tell model, don't crash
                    result = f"Error: {e}"

            tools_used.append(
                {"name": tc["name"], "args": tc["args"], "result": str(result)}
            )
            # tool_call_id links result to its request
            messages.append(ToolMessage(content=str(result), tool_call_id=tc["id"]))

    # safety: max_steps hit -> force final answer without tools
    messages.append(
        HumanMessage(content="Answer now using the tool results above. Do not call any tools.")
    )
    final = _llm.invoke(messages)
    return {"answer": final.content, "tools_used": tools_used}