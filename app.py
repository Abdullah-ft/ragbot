import html
import time
import streamlit as st

st.set_page_config(
    page_title="RAGBot",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ───────────────────────── STYLES ─────────────────────────
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Space+Grotesk:wght@500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

:root{
  --bg:#0B0F1A; --panel:#111827; --panel2:#0F1524;
  --border:rgba(148,163,184,.14); --text:#E5E7EB; --muted:#94A3B8;
  --violet:#8B5CF6; --cyan:#22D3EE; --pink:#F472B6;
  --grad:linear-gradient(135deg,#8B5CF6 0%,#22D3EE 100%);
}

html, body, .stApp, .stMarkdown, p, li, button, input, textarea, label{
  font-family:'Inter',sans-serif !important;
}
[data-testid="stIconMaterial"], span[class*="material"]{
  font-family:'Material Symbols Rounded','Material Symbols Outlined' !important;
}
code, pre, .mono{ font-family:'JetBrains Mono',monospace !important; }

/* animated background */
.stApp{
  background:
    radial-gradient(900px 500px at 8% -10%, rgba(139,92,246,.18), transparent 60%),
    radial-gradient(800px 500px at 100% 0%, rgba(34,211,238,.12), transparent 55%),
    radial-gradient(700px 500px at 50% 120%, rgba(244,114,182,.08), transparent 60%),
    var(--bg);
  background-attachment:fixed;
}
#MainMenu, footer{ visibility:hidden; }
header[data-testid="stHeader"]{ background:transparent; }
.block-container{ padding-top:2.2rem; padding-bottom:7rem; max-width:980px; }

/* scrollbar */
::-webkit-scrollbar{ width:8px; height:8px; }
::-webkit-scrollbar-thumb{ background:#273044; border-radius:8px; }
::-webkit-scrollbar-thumb:hover{ background:#3a4660; }

/* keyframes */
@keyframes fadeUp{ from{opacity:0; transform:translateY(14px);} to{opacity:1; transform:translateY(0);} }
@keyframes fadeIn{ from{opacity:0;} to{opacity:1;} }
@keyframes float{ 0%,100%{transform:translateY(0);} 50%{transform:translateY(-8px);} }
@keyframes gradShift{ 0%{background-position:0% 50%;} 50%{background-position:100% 50%;} 100%{background-position:0% 50%;} }
@keyframes pulse{ 0%,100%{box-shadow:0 0 0 0 rgba(139,92,246,.45);} 50%{box-shadow:0 0 0 10px rgba(139,92,246,0);} }
@keyframes bounce{ 0%,80%,100%{transform:scale(.55); opacity:.4;} 40%{transform:scale(1); opacity:1;} }
@keyframes blink{ 50%{opacity:0;} }
@keyframes shimmer{ 0%{background-position:-200% 0;} 100%{background-position:200% 0;} }

/* hero */
.hero{ text-align:center; padding:1.2rem 0 .4rem; animation:fadeUp .7s ease both; }
.orb{
  width:74px; height:74px; margin:0 auto 14px; border-radius:22px;
  background:var(--grad); display:flex; align-items:center; justify-content:center;
  font-size:2rem; animation:float 4s ease-in-out infinite, pulse 3s infinite;
  box-shadow:0 10px 40px rgba(139,92,246,.35);
}
.hero h1{
  font-family:'Space Grotesk',sans-serif !important; font-weight:700; font-size:3rem; margin:0;
  letter-spacing:-.03em;
  background:linear-gradient(90deg,#fff,#c4b5fd,#67e8f9,#fff); background-size:300% 100%;
  -webkit-background-clip:text; -webkit-text-fill-color:transparent; animation:gradShift 8s ease infinite;
}
.hero p{ color:var(--muted); font-size:1.02rem; margin:.5rem auto 0; max-width:620px; line-height:1.6; }
.badges{ display:flex; gap:8px; justify-content:center; flex-wrap:wrap; margin-top:1rem; }
.badge{
  font-size:.72rem; padding:5px 12px; border-radius:999px; color:#cbd5e1;
  background:rgba(255,255,255,.04); border:1px solid var(--border); backdrop-filter:blur(6px);
  transition:all .25s ease;
}
.badge:hover{ border-color:var(--violet); color:#fff; transform:translateY(-2px); }

.section-label{
  color:var(--muted); font-size:.74rem; letter-spacing:.14em; text-transform:uppercase;
  margin:2rem 0 .7rem; text-align:center; animation:fadeIn 1s ease both;
}

/* chat messages */
[data-testid="stChatMessage"]{
  background:rgba(17,24,39,.65); border:1px solid var(--border); border-radius:18px;
  padding:1rem 1.2rem; margin-bottom:.9rem; backdrop-filter:blur(10px);
  animation:fadeUp .45s ease both; transition:border-color .25s ease, transform .25s ease;
}
[data-testid="stChatMessage"]:hover{ border-color:rgba(139,92,246,.38); }
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]){
  background:linear-gradient(135deg,rgba(139,92,246,.16),rgba(34,211,238,.07));
  border-color:rgba(139,92,246,.30);
}
[data-testid="stChatMessage"] p{ line-height:1.7; font-size:.97rem; }
[data-testid="stChatMessageAvatarUser"]{ background:var(--grad) !important; color:#fff !important; }
[data-testid="stChatMessageAvatarAssistant"]{ background:#1e293b !important; color:var(--cyan) !important; border:1px solid var(--border); }

/* chat input */
[data-testid="stBottom"] > div{ background:transparent !important; }
[data-testid="stChatInput"]{
  background:rgba(17,24,39,.9) !important; border:1px solid var(--border) !important;
  border-radius:18px !important; box-shadow:0 8px 30px rgba(0,0,0,.35);
  transition:all .3s ease;
}
[data-testid="stChatInput"]:focus-within{
  border-color:var(--violet) !important;
  box-shadow:0 0 0 3px rgba(139,92,246,.22), 0 8px 30px rgba(0,0,0,.4);
}
[data-testid="stChatInput"] textarea{ color:var(--text) !important; font-size:.97rem; }
[data-testid="stChatInputSubmitButton"]{ background:var(--grad) !important; border-radius:12px !important; color:#fff !important; transition:transform .2s ease; }
[data-testid="stChatInputSubmitButton"]:hover{ transform:scale(1.08); }

/* buttons (suggestions + sidebar) */
.stButton > button{
  width:100%; text-align:left; background:rgba(17,24,39,.7); color:var(--text);
  border:1px solid var(--border); border-radius:14px; padding:.85rem 1rem; font-size:.9rem;
  transition:all .28s cubic-bezier(.2,.8,.2,1); animation:fadeUp .6s ease both;
}
.stButton > button:hover{
  border-color:var(--violet); background:rgba(139,92,246,.12); color:#fff;
  transform:translateY(-3px); box-shadow:0 10px 26px rgba(139,92,246,.22);
}
.stButton > button:active{ transform:translateY(0) scale(.98); }

/* sidebar */
[data-testid="stSidebar"]{
  background:linear-gradient(180deg,#0e1424 0%,#0a0e1a 100%);
  border-right:1px solid var(--border);
}
.brand{ display:flex; align-items:center; gap:12px; margin-bottom:.4rem; animation:fadeIn .8s ease both; }
.brand .logo{ width:42px; height:42px; border-radius:12px; background:var(--grad); display:flex; align-items:center; justify-content:center; font-size:1.3rem; }
.brand .name{ font-family:'Space Grotesk',sans-serif !important; font-weight:700; font-size:1.35rem; color:#fff; line-height:1.1; }
.brand .tag{ color:var(--muted); font-size:.72rem; }
.side-title{ color:var(--muted); font-size:.7rem; letter-spacing:.14em; text-transform:uppercase; margin:1.4rem 0 .6rem; }
.stat-grid{ display:grid; grid-template-columns:1fr 1fr; gap:10px; }
.stat{
  background:rgba(255,255,255,.03); border:1px solid var(--border); border-radius:14px; padding:.8rem;
  text-align:center; transition:all .25s ease;
}
.stat:hover{ border-color:var(--cyan); transform:translateY(-2px); }
.stat b{ display:block; font-family:'Space Grotesk',sans-serif !important; font-size:1.5rem; color:#fff; }
.stat span{ color:var(--muted); font-size:.7rem; }
.chip{
  display:inline-block; margin:3px 3px 3px 0; padding:4px 10px; border-radius:8px; font-size:.72rem;
  background:rgba(139,92,246,.12); border:1px solid rgba(139,92,246,.28); color:#ddd6fe;
}
.status{ display:flex; align-items:center; gap:8px; color:#86efac; font-size:.78rem; margin-top:.6rem; }
.dot{ width:8px; height:8px; border-radius:50%; background:#22c55e; box-shadow:0 0 10px #22c55e; animation:pulse 2.4s infinite; }

/* thinking indicator */
.thinking{ display:flex; align-items:center; gap:10px; color:var(--muted); font-size:.92rem; }
.thinking .d{ display:inline-flex; gap:5px; }
.thinking .d i{ width:8px; height:8px; border-radius:50%; background:var(--grad); display:block; animation:bounce 1.3s infinite ease-in-out; }
.thinking .d i:nth-child(2){ animation-delay:.16s; }
.thinking .d i:nth-child(3){ animation-delay:.32s; }
.thinking .txt{
  background:linear-gradient(90deg,#64748b,#e2e8f0,#64748b); background-size:200% 100%;
  -webkit-background-clip:text; -webkit-text-fill-color:transparent; animation:shimmer 2s linear infinite;
}

/* meta + sources */
.meta{ display:flex; gap:8px; flex-wrap:wrap; margin-top:.5rem; animation:fadeIn .6s ease both; }
.pill{ font-size:.72rem; padding:3px 10px; border-radius:999px; background:rgba(255,255,255,.04); border:1px solid var(--border); color:var(--muted); }
.pill.ok{ color:#86efac; border-color:rgba(34,197,94,.3); }
.pill.warn{ color:#fcd34d; border-color:rgba(245,158,11,.3); }

[data-testid="stExpander"]{
  border:1px solid var(--border) !important; border-radius:14px !important;
  background:rgba(15,21,36,.7) !important; margin-top:.6rem; overflow:hidden; transition:border-color .25s ease;
}
[data-testid="stExpander"]:hover{ border-color:rgba(34,211,238,.4) !important; }
[data-testid="stExpander"] summary{ font-weight:500; color:#cbd5e1; }

.src{
  border-left:3px solid var(--violet); background:rgba(255,255,255,.03); border-radius:0 12px 12px 0;
  padding:.7rem .9rem; margin:.55rem 0; animation:fadeUp .5s ease both; transition:all .25s ease;
}
.src:hover{ background:rgba(139,92,246,.08); border-left-color:var(--cyan); transform:translateX(4px); }
.src .top{ display:flex; align-items:center; gap:8px; margin-bottom:.35rem; }
.src .pg{ font-family:'JetBrains Mono',monospace !important; font-size:.72rem; background:var(--grad); color:#fff; padding:2px 9px; border-radius:6px; font-weight:500; }
.src .rank{ color:var(--muted); font-size:.72rem; }
.src .body{ color:#cbd5e1; font-size:.85rem; line-height:1.6; white-space:pre-wrap; }

.cursor{ display:inline-block; width:8px; height:1.05em; background:var(--cyan); margin-left:2px; vertical-align:text-bottom; animation:blink 1s step-end infinite; }
.calc-res{
  display:flex; justify-content:space-between; align-items:center; gap:8px;
  margin-top:.5rem; padding:.6rem .8rem; border-radius:12px;
  background:rgba(34,211,238,.08); border:1px solid rgba(34,211,238,.3);
  animation:fadeUp .3s ease both;
}
.calc-res span{ color:var(--muted); font-size:.75rem; word-break:break-all; }
.calc-res b{ font-family:'JetBrains Mono',monospace !important; color:#67e8f9; font-size:1rem; }
.calc-res.err{ background:rgba(245,158,11,.08); border-color:rgba(245,158,11,.3); }
.calc-res.err b{ color:#fcd34d; font-size:.78rem; }
[data-testid="stSidebar"] input{ color:var(--text) !important; font-family:'JetBrains Mono',monospace !important; }
hr{ border-color:var(--border) !important; }
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)


# ───────────────────────── AGENT LOADER ─────────────────────────
@st.cache_resource(show_spinner="Loading agent & knowledge base…")
def load_agent():
    import agent  # loads tools -> rag -> FAISS + embeddings + LLM once
    return agent


agent = load_agent()

# ───────────────────────── STATE ─────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "pending" not in st.session_state:
    st.session_state.pending = None

SUGGESTIONS = [
    ("💡", "What is feature engineering?"),
    ("🚀", "Why is feature engineering important?"),
    ("🧩", "What are the different types of feature engineering?"),
    ("🎯", "What are the methods of feature selection?"),
    ("🧮", "What is 125 * 48?"),
    ("➗", "Calculate (250 + 750) / 4"),
]


# ───────────────────────── HELPERS ─────────────────────────
def sources_from_tools(tools_used):
    """Parse knowledge_search tool output back into source dicts."""
    out = []
    for t in tools_used:
        if t["name"] != "knowledge_search":
            continue
        for chunk in t["result"].split("\n\n---\n\n"):
            if chunk.startswith("[Page ") and "]" in chunk:
                end = chunk.index("]")
                try:
                    page = int(chunk[6:end])
                except ValueError:
                    continue
                out.append({"page": page, "text": chunk[end + 1:].strip()})
    return out


def render_sources(sources):
    if not sources:
        return
    with st.expander(f"📚  Sources  ·  {len(sources)} chunk(s) retrieved"):
        for i, s in enumerate(sources, 1):
            snippet = html.escape(s["text"][:450]) + ("…" if len(s["text"]) > 450 else "")
            st.markdown(
                f"""<div class="src" style="animation-delay:{i*0.06}s">
                      <div class="top"><span class="pg">PAGE {s['page']}</span>
                      <span class="rank">Match #{i}</span></div>
                      <div class="body">{snippet}</div></div>""",
                unsafe_allow_html=True,
            )


def render_meta(msg):
    tools = msg.get("tools", [])
    if msg.get("sources"):
        status = '<span class="pill ok">● Grounded in document</span>'
    elif "calculator" in tools:
        status = '<span class="pill ok">● Calculated</span>'
    elif "knowledge_search" in tools:
        status = '<span class="pill warn">● Not found in document</span>'
    else:
        status = '<span class="pill">● Direct answer</span>'

    tool_pills = "".join(
        f'<span class="pill">🛠 {html.escape(t)}</span>' for t in dict.fromkeys(tools)
    )
    st.markdown(
        f"""<div class="meta">{status}{tool_pills}
            <span class="pill">⏱ {msg.get('latency', 0):.1f}s</span>
            <span class="pill">📄 {len(msg.get('sources', []))} sources</span></div>""",
        unsafe_allow_html=True,
    )


def typewriter(placeholder, text, delay=0.012):
    shown = ""
    for word in text.split(" "):
        shown += word + " "
        placeholder.markdown(shown + '<span class="cursor"></span>', unsafe_allow_html=True)
        time.sleep(delay)
    placeholder.markdown(text)


# ───────────────────────── INPUT (read first) ─────────────────────────
prompt = st.chat_input("Ask about feature engineering…")
if st.session_state.pending:
    prompt, st.session_state.pending = st.session_state.pending, None

# ───────────────────────── HERO / WELCOME ─────────────────────────
if not st.session_state.messages and not prompt:
    st.markdown(
        """<div class="hero">
             <div class="orb">🧠</div>
             <h1>RAGBot</h1>
             <p>Ask anything about <b>Feature Engineering &amp; EDA</b>. Answers are retrieved from your
             document using semantic search and generated by GPT-OSS, with sources you can verify.</p>
             <div class="badges">
               <span class="badge">🔎 Semantic Search</span>
               <span class="badge">⚡ Groq-Powered</span>
               <span class="badge">📚 Source Citations</span>
               <span class="badge">🛡️ No Hallucination</span>
               <span class="badge">🧮 Calculator Tool</span>
             </div></div>
           <div class="section-label">Try asking</div>""",
        unsafe_allow_html=True,
    )
    cols = st.columns(2)
    for i, (icon, q) in enumerate(SUGGESTIONS):
        if cols[i % 2].button(f"{icon}  {q}", key=f"sg{i}"):
            st.session_state.pending = q
            st.rerun()
else:
    st.markdown(
        """<div class="hero" style="padding:0 0 .6rem">
             <h1 style="font-size:1.9rem">🧠 RAGBot</h1></div>""",
        unsafe_allow_html=True,
    )

# ───────────────────────── HISTORY ─────────────────────────
for m in st.session_state.messages:
    avatar = ":material/person:" if m["role"] == "user" else ":material/auto_awesome:"
    with st.chat_message(m["role"], avatar=avatar):
        st.markdown(m["content"])
        if m["role"] == "assistant":
            render_meta(m)
            render_sources(m.get("sources", []))

# ───────────────────────── PROCESS NEW QUESTION ─────────────────────────
if prompt:
    # history = everything BEFORE this prompt (Part 9 memory)
    history = [{"role": m["role"], "content": m["content"]}
               for m in st.session_state.messages]

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar=":material/person:"):
        st.markdown(prompt)

    with st.chat_message("assistant", avatar=":material/auto_awesome:"):
        slot = st.empty()
        slot.markdown(
            """<div class="thinking"><span class="d"><i></i><i></i><i></i></span>
               <span class="txt">Agent thinking &amp; running tools…</span></div>""",
            unsafe_allow_html=True,
        )

        t0 = time.time()
        try:
            result = agent.run_agent_loop(prompt, history)
            answer = result["answer"]
            tools = [t["name"] for t in result["tools_used"]]
            sources = sources_from_tools(result["tools_used"])
        except Exception as e:
            answer = f"⚠️ Something went wrong: `{e}`"
            tools = []
            sources = []

        latency = time.time() - t0
        typewriter(slot, answer)

        msg = {"role": "assistant", "content": answer, "sources": sources, "tools": tools, "latency": latency}
        render_meta(msg)
        render_sources(sources)

    st.session_state.messages.append(msg)
    # NO st.rerun() here

# ───────────────────────── SIDEBAR (render last = fresh counters) ─────────────────────────
with st.sidebar:
    st.markdown(
        """<div class="brand"><div class="logo">🧠</div>
           <div><div class="name">RAGBot</div>
           <div class="tag">Agentic Knowledge Assistant</div></div></div>
           <div class="status"><span class="dot"></span> Knowledge base online</div>""",
        unsafe_allow_html=True,
    )

    st.markdown('<div class="side-title">Session</div>', unsafe_allow_html=True)
    n_q = sum(1 for m in st.session_state.messages if m["role"] == "user")
    n_a = sum(1 for m in st.session_state.messages if m["role"] == "assistant")
    st.markdown(
        f"""<div class="stat-grid">
              <div class="stat"><b>{n_q}</b><span>Questions</span></div>
              <div class="stat"><b>{n_a}</b><span>Answers</span></div>
            </div>""",
        unsafe_allow_html=True,
    )

    st.markdown('<div class="side-title">Knowledge Source</div>', unsafe_allow_html=True)
    st.markdown(
        """<span class="chip">📄 feature_engineering.pdf</span>
           <span class="chip">18 pages</span>""",
        unsafe_allow_html=True,
    )

    st.markdown('<div class="side-title">🧮 Calculator</div>', unsafe_allow_html=True)
    expr = st.text_input(
        "Expression",
        placeholder="e.g. (125 * 48) / 4  → press Enter",
        key="calc_expr",
        label_visibility="collapsed",
    )
    if expr.strip():
        res = agent.calculator.invoke({"expression": expr})
        cls = "err" if res.startswith("Error") else ""
        st.markdown(
            f"""<div class="calc-res {cls}"><span>{html.escape(expr)} =</span>
                <b>{html.escape(res)}</b></div>""",
            unsafe_allow_html=True,
        )

    st.markdown('<div class="side-title">Agent Tools</div>', unsafe_allow_html=True)
    st.markdown(
        """<span class="chip">🧮 calculator</span>
           <span class="chip">🔎 knowledge_search</span>""",
        unsafe_allow_html=True,
    )

    st.markdown('<div class="side-title">Powered by</div>', unsafe_allow_html=True)
    st.markdown(
        """<span class="chip">LangChain</span><span class="chip">GPT-OSS 20B</span>
           <span class="chip">Groq</span><span class="chip">FAISS</span>
           <span class="chip">MiniLM-L6</span><span class="chip">Streamlit</span>""",
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🗑️  Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()