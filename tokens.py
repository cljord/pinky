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