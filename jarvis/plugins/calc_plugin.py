"""Math calculation plugin."""

from __future__ import annotations

import ast
import operator
from typing import Any

from jarvis.plugins.base import Plugin

_OPERATORS: dict[type, Any] = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.FloorDiv: operator.floordiv,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def _safe_eval(node: ast.AST) -> float:
    """Recursively evaluate an AST node using only arithmetic operators."""
    if isinstance(node, ast.Expression):
        return _safe_eval(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return float(node.value)
    if isinstance(node, ast.BinOp):
        op = _OPERATORS.get(type(node.op))
        if op is None:
            raise ValueError(f"Unsupported operator: {type(node.op).__name__}")
        return op(_safe_eval(node.left), _safe_eval(node.right))
    if isinstance(node, ast.UnaryOp):
        op = _OPERATORS.get(type(node.op))
        if op is None:
            raise ValueError(f"Unsupported operator: {type(node.op).__name__}")
        return op(_safe_eval(node.operand))
    raise ValueError(f"Unsupported expression: {ast.dump(node)}")


class CalcPlugin(Plugin):
    name = "calc"
    description = "Evaluate a math expression — e.g. calc 2 + 2"

    def execute(self, args: str) -> str:
        if not args.strip():
            return "Usage: calc <expression>  (e.g. calc 2 + 2)"
        try:
            tree = ast.parse(args.strip(), mode="eval")
            result = _safe_eval(tree)
            if result == int(result):
                return str(int(result))
            return str(result)
        except (ValueError, SyntaxError, ZeroDivisionError) as exc:
            return f"Error: {exc}"
