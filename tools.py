import ast
import operator as op
from rag import retrieve, format_context  # reuse loaded FAISS, no rebuild

from langchain_core.tools import tool

_OPS = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
    ast.FloorDiv: op.floordiv,
    ast.Mod: op.mod,
    ast.Pow: op.pow,
    ast.USub: op.neg,
    ast.UAdd: op.pos,
}

MAX_EXP = 1000
MAX_BITS = 10_000


def _eval(node):
    # numbers only (no bool, no str)
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            return node.value
        raise ValueError("Only numbers allowed")

    # a + b, a * b, a ** b ...
    if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
        left = _eval(node.left)
        right = _eval(node.right)
        if isinstance(node.op, ast.Pow):
            if abs(right) > MAX_EXP:
                raise ValueError("Exponent too large")
            if isinstance(left, int) and isinstance(right, int) and right > 0:
                if left.bit_length() * right > MAX_BITS:
                    raise ValueError("Result too large")
        return _OPS[type(node.op)](left, right)

    # -a, +a
    if isinstance(node, ast.UnaryOp) and type(node.op) in _OPS:
        return _OPS[type(node.op)](_eval(node.operand))

    raise ValueError("Unsupported expression")


@tool
def calculator(expression: str) -> str:
    """Evaluate a mathematical expression and return the numeric result.
    Use this for ANY arithmetic or math calculation, e.g. '125 * 48', '(250 + 750) / 4', '2 ** 10'.
    Supports + - * / // % ** and parentheses. Input must be a plain math expression
    with numbers only (no words, no variables)."""
    try:
        expr = (
            expression.strip()
            .replace("×", "*")
            .replace("÷", "/")
            .replace("^", "**")
            .replace(",", "")
        )
        if not expr:
            return "Error: empty expression."

        tree = ast.parse(expr, mode="eval")
        result = _eval(tree.body)

        if isinstance(result, float) and result.is_integer():
            result = int(result)
        return str(result)

    except ZeroDivisionError:
        return "Error: division by zero."
    except SyntaxError:
        return "Error: invalid mathematical expression."
    except (ValueError, TypeError, OverflowError) as e:
        return f"Error: {e}"

@tool
def knowledge_search(query: str) -> str:
    """Search the feature engineering / EDA knowledge base (PDF document).
    Use this for ANY question about feature engineering, EDA, feature selection,
    encoding, scaling, or other topics from the document.
    Input: a short natural-language search query.
    Returns relevant document passages with page numbers."""
    try:
        results = retrieve(query)
        if not results:
            return "No relevant information found in the knowledge base."
        return format_context(results)
    except Exception as e:
        return f"Error searching knowledge base: {e}"