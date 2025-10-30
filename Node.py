from Token import Token


class Node:
    token: Token = None
    left: 'Node' = None
    right: 'Node' = None

    def __init__(self, token: Token, left=None, right=None):
        self.token = token
        self.left = left
        self.right = right

    def __str__(self):
        return f'{self.token}'
    def __repr__(self):
        return f'{self.token}'

