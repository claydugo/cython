# mode: error


def default_order[T = int, U]():
    pass


type StarredDefault[T = *int] = T


_ERRORS = """
4:27: non-default type parameter 'U' follows default type parameter
8:24: starred expression is not allowed here
"""
