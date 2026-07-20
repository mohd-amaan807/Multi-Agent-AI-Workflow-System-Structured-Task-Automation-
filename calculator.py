import re

# Only digits, arithmetic operators, parentheses, decimal points, and whitespace allowed.
# This blocks arbitrary code execution through eval().
_SAFE_EXPRESSION = re.compile(r"^[0-9+\-*/().\s]+$")


def calculator_tool(expression: str) -> str:
    """Safely evaluates a basic arithmetic expression. Rejects anything containing
    letters, function calls, or other non-arithmetic characters."""
    if not _SAFE_EXPRESSION.match(expression):
        return f"Error: '{expression}' contains disallowed characters."
    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return str(result)
    except Exception as e:
        return f"Error evaluating '{expression}': {str(e)}"