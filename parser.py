from dataclasses import dataclass
from tokens import *

@dataclass
class Parser:
  tokens: list[Token]
  start: int
  current: int

def peek(p: Parser):
  return p.tokens[p.current]

def is_at_end(p: Parser):
  return p.current >= len(p.tokens)

def advance(p: Parser):
  token = p.tokens[p.current]
  p.current += 1
  return token

def match(p: Parser, expected):
  if is_at_end(p):
    return False
  if p.peek().token_type == expected:
    advance(p)
    return True
  return False

def parse_primary(p: Parser):
  pass
