from dataclasses import dataclass
from tokens import *

@dataclass
class Lexer:
  source: str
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

def add_token(l: Lexer, t: Token):
  l.tokens.append(t)

def match(l: Lexer, expected: str):
  if is_at_end(l):
    return False
  if not peek(l) == expected:
    return False
  l.current = l.current + 1
  return True

def tokenize(l: Lexer):
  while l.current < len(l.source):
    ch = advance(l)
    if ch == "=":
      pass
    elif ch == "<":
      if match(l, "="):
        add_token(l, Token(TOK_LE, "<="))
      else:
        add_token(l, Token(TOK_LT, "<"))
  return l.tokens

