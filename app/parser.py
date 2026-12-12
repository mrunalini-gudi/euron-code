"""Safe expression parser — no eval, no exec.

Supports +, -, *, /, ** and parentheses with standard precedence.
Numbers may be integers or decimals (e.g. -3.14).
"""

import re


class ParseError(Exception):
    pass


def parse_and_eval(expression: str) -> float:
    tokens = _tokenize(expression)
    pos, value = _parse_expression(tokens, 0)
    if pos < len(tokens):
        raise ParseError(f"Unexpected token: {tokens[pos]}")
    return value


# ---------------------------------------------------------------------------
# Tokenizer
# ---------------------------------------------------------------------------
def _tokenize(text: str) -> list[str]:
    tokens: list[str] = []
    i = 0
    while i < len(text):
        ch = text[i]
        if ch.isspace():
            i += 1
            continue
        # Operators: **, +, -, *, /
        if text[i:i + 2] == "**":
            tokens.append("**")
            i += 2
            continue
        if ch in "+-*/":
            # Unary vs. binary +/- is decided by the parser, not here
            tokens.append(ch)
            i += 1
            continue
        if ch == "(":
            tokens.append("(")
            i += 1
            continue
        if ch == ")":
            tokens.append(")")
            i += 1
            continue
        # Number (integer or decimal)
        if ch.isdigit() or ch == ".":
            j = i
            while j < len(text) and (text[j].isdigit() or text[j] == "."):
                j += 1
            tokens.append(text[i:j])
            i = j
            continue
        raise ParseError(f"Unexpected character: {ch!r}")
    return tokens


def _is_number(token: str) -> bool:
    try:
        float(token)
        return True
    except (ValueError, OverflowError):
        return False


# ---------------------------------------------------------------------------
# Recursive-descent parser
# Precedence, tightest first: parens, ** (right-assoc), unary + -, * /, + -
# ---------------------------------------------------------------------------
def _parse_expression(tokens: list[str], pos: int) -> tuple[int, float]:
    return _parse_add_sub(tokens, pos)


def _parse_add_sub(tokens: list[str], pos: int) -> tuple[int, float]:
    pos, left = _parse_mul_div(tokens, pos)
    while pos < len(tokens) and tokens[pos] in ("+", "-"):
        op = tokens[pos]
        pos += 1
        pos, right = _parse_mul_div(tokens, pos)
        if op == "+":
            left = left + right
        else:
            left = left - right
    return pos, left


def _parse_mul_div(tokens: list[str], pos: int) -> tuple[int, float]:
    pos, left = _parse_unary(tokens, pos)
    while pos < len(tokens) and tokens[pos] in ("*", "/"):
        op = tokens[pos]
        pos += 1
        pos, right = _parse_unary(tokens, pos)
        if op == "*":
            left = left * right
        else:
            if right == 0:
                raise ParseError("Division by zero")
            left = left / right
    return pos, left


def _parse_unary(tokens: list[str], pos: int) -> tuple[int, float]:
    # A loop, so a long run of signs cannot exhaust the recursion limit
    negate = False
    while pos < len(tokens) and tokens[pos] in ("+", "-"):
        negate ^= tokens[pos] == "-"
        pos += 1
    pos, value = _parse_power(tokens, pos)
    return pos, -value if negate else value


def _parse_power(tokens: list[str], pos: int) -> tuple[int, float]:
    pos, base = _parse_atom(tokens, pos)
    if pos < len(tokens) and tokens[pos] == "**":
        pos += 1
        # Right-associative, and the exponent may be signed: 2 ** -1
        pos, exp = _parse_unary(tokens, pos)
        return pos, base ** exp
    return pos, base


def _parse_atom(tokens: list[str], pos: int) -> tuple[int, float]:
    if pos >= len(tokens):
        raise ParseError("Unexpected end of expression")
    token = tokens[pos]
    if token == "(":
        pos += 1
        pos, value = _parse_expression(tokens, pos)
        if pos >= len(tokens) or tokens[pos] != ")":
            raise ParseError("Missing closing parenthesis")
        pos += 1
        return pos, value
    if _is_number(token):
        return pos + 1, float(token)
    raise ParseError(f"Unexpected token: {token!r}")
