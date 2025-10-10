from dataclasses import dataclass

@dataclass
class Token:
  token_type: str
  token_value: str

TOK_STR = "TOK_STR"
TOK_NUM = "TOK_NUM"
TOK_IF = "TOK_IF"
TOK_ELSE = "TOK_ELSE"
TOK_END = "TOK_END"
TOK_FUNC = "TOK_FUNC"
TOK_LPAREN = "TOK_LPAREN"
TOK_RPAREN = "TOK_RPAREN"
TOK_IDENT = "TOK_IDENT"
TOK_RET = "TOK_RET"
TOK_PRINTLN = "TOK_PRINTLN"
TOK_LE = "TOK_LE"
TOK_LT = "TOK_LT"
TOK_DO = "TOK_DO"
TOK_THEN = "TOK_THEN"
TOK_PLUS = "TOK_PLUS"
TOK_MINUS = "TOK_MINUS"

keywords = {
  "func": TOK_FUNC,
  "println": TOK_PRINTLN,
  "if": TOK_IF,
  "else": TOK_ELSE,
  "ret": TOK_RET,
  "end": TOK_END,
  "do": TOK_DO,
  "then": TOK_THEN,
}
