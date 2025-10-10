from dataclasses import dataclass
from tokens import *

@dataclass
class Lexer:
  source: str
  start: int
  current: int
  tokens: list[Token]

def peek(l: Lexer):
  return l.source[l.current]

def advance(l: Lexer):
  t = peek(l)
  l.current += 1
  return t

def is_at_end(l: Lexer):
  return l.current >= len(l.source)

def add_token(l: Lexer, token_type):
  token_value = l.source[l.start:l.current]
  token = Token(token_type, token_value)
  l.tokens.append(token)

def match(l: Lexer, expected: str):
  if is_at_end(l):
    return False
  if not peek(l) == expected:
    return False
  l.current = l.current + 1
  return True

def handle_identifier(l: Lexer):
  while peek(l).isalnum():
    advance(l)
  token_value = l.source[l.start:l.current]
  token_type = keywords.get(token_value, TOK_IDENT)
  add_token(l, token_type)

def handle_number(l: Lexer):
  while peek(l).isalpha():
    advance(l)
  add_token(l, TOK_NUM)

def tokenize(l: Lexer):
  while l.current < len(l.source):
    l.start = l.current
    ch = advance(l)
    if ch == "=":
      pass
    elif ch == "<":
      if match(l, "="):
        add_token(l, TOK_LE)
      else:
        add_token(l, TOK_LT)
    elif ch == "(":
      add_token(l, TOK_LPAREN)
    elif ch == ")":
      add_token(l, TOK_RPAREN)
    elif ch == "+":
      add_token(l, TOK_PLUS)
    elif ch == "-":
      add_token(l, TOK_MINUS)
    elif ch.isnumeric():
      handle_number(l)
    elif ch.isalpha():
      handle_identifier(l)
  return l.tokens

