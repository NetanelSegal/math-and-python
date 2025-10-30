from enum import Enum


class TokenType(Enum):
    EOF = 0
    NUM = 1
    LPAREN = 2
    RPAREN = 3
    PLUS = 10
    MINUS = 11
    MUL = 100
    DIV = 101
    POW = 1000


OperatorsTokenTypes: list[TokenType] = [TokenType.MINUS, TokenType.PLUS, TokenType.DIV, TokenType.MUL, TokenType.POW]
ParenTokenTypes: list[TokenType] = [TokenType.LPAREN, TokenType.RPAREN]
TokenTypes: list[TokenType] = OperatorsTokenTypes + ParenTokenTypes
TokenTypes.append(TokenType.EOF)


class Token:
    tok_type: TokenType
    lexeme: str
    value: float | None
    pos: int

    def __init__(self, tok_type: TokenType, lexeme: str, value: float | None, pos: int):
        self.tok_type = tok_type
        self.lexeme = lexeme
        self.value = value
        self.pos = pos

    def __str__(self):
        return (f'Token'
                f'\ttype: {self.tok_type}\n'
                f'\t\tvalue: {self.value}\n'
                f'\t\tlexeme: {self.lexeme}\n'
                f'\t\tpos: {self.pos}\n')

    def __repr__(self):
        return (f'{self.tok_type.name}({self.lexeme})')


def create_token(lexeme: str, pos: int) -> Token:
    tok_type: TokenType | None = None
    value: float | None = None
    if lexeme == '+':
        tok_type = TokenType.PLUS
    elif lexeme == '-':
        tok_type = TokenType.MINUS
    elif lexeme == '*':
        tok_type = TokenType.MUL
    elif lexeme == '/':
        tok_type = TokenType.DIV
    elif lexeme == '^':
        tok_type = TokenType.POW
    elif lexeme == '(':
        tok_type = TokenType.LPAREN
    elif lexeme == ')':
        tok_type = TokenType.RPAREN
    elif lexeme == '':
        tok_type = TokenType.EOF
    elif lexeme != ' ':
        try:
            value = float(lexeme)
            tok_type = TokenType.NUM
        except ValueError:
            raise ValueError('Invalid input')
    return Token(tok_type, lexeme, value, pos)


def tokenize(exp: str):
    res: list[Token] = []
    i: int = 0
    curr: str = ''
    pos: int = 0
    current_is_number: bool = False
    length = len(exp)
    while i < length:
        ch = exp[i]
        if ch == '.' or ch.isdigit():
            if ch == '.' and (ch in curr or (curr == '' and (i + 1 >= length or not exp[i + 1].isdigit()))):
                raise ValueError(f'Invalid input, ch: \'{ch}\' in index:{i}')
            elif not current_is_number:
                current_is_number = True
                pos = i
            curr += ch
        elif ch in '+-*/^()':
            if curr != '':
                res.append(create_token(curr, pos))
                curr = ''
            current_is_number = False
            res.append(create_token(ch, i))
        elif ch == ' ':
            if curr != '':
                res.append(create_token(curr, pos))
                curr = ''
            current_is_number = False
        else:
            raise ValueError(f'Invalid input, ch: \'{ch}\' in index:{i}')
        i += 1

    if curr != '':
        res.append(create_token(curr, pos))

    res.append(Token(TokenType.EOF, '', None, len(exp)))

    return res
