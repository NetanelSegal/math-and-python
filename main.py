from Token import tokenize, Token, TokenType, OperatorsTokenTypes, ParenTokenTypes
from Node import Node


def parse_number(tokens: list[Token], i: int) -> tuple[Node, int]:
    if tokens[i].tok_type != TokenType.NUM:
        raise ValueError(f'Expected a number and got a {tokens[i].tok_type.name} at index {i}')
    return Node(tokens[i]), i + 1


def parse_expr_pm(tokens: list[Token], i: int) -> tuple[Node, int]:
    if tokens[i].tok_type == TokenType.EOF:
        return
    left, i = parse_number(tokens, i)
    op = Node(tokens[i])
    right, i = parse_number(tokens, i + 1)

    op.left = left
    op.right = right

    if tokens[i].tok_type in [TokenType.PLUS, TokenType.MINUS]:
        next, i = parse_expr_pm(tokens, i - 1)
        next.left = op
        return next, i

    return op, i


class Parser:
    @staticmethod
    def parse(tokens: list[Token]):
        print(tokens)
        res, i = parse_expr_pm(tokens, 0)
        Parser.print_tree(res)

        return res

    @staticmethod
    def print_tree(head: Node):
        if head == None:
            return
        Parser.print_tree(head.left)
        print(head.token.lexeme)
        Parser.print_tree(head.right)


def plus(head: Node) -> float:
    return compute(head.left) + compute(head.right)


def minus(head: Node) -> float:
    return compute(head.left) - compute(head.right)


def compute(head: Node) -> float | None:
    if head.token.tok_type == TokenType.NUM:
        print(head.token.value)
        return head.token.value
    elif head.token.tok_type == TokenType.PLUS:
        res = plus(head)
        print('added')
        return res
    elif head.token.tok_type == TokenType.MINUS:
        res = minus(head)
        print('subtructed')
        return res
    return None


if __name__ == "__main__":
    s = '10+1-1-1'
    print(s, "=>")
    try:
        result = Parser.parse(tokenize(s))
        print('result', compute(result))
    except Exception as e:
        print("ERROR:", e)
