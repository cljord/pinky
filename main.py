from lexer import tokenize, Lexer

if __name__ == "__main__":
  with open("fibonacci.pinky", "r") as f:
    source = f.read()
  lexer = Lexer(source, 0, 0, [])
  tokens = tokenize(lexer)
  print("TOKENS")
  print(tokens)
