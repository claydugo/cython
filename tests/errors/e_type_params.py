# mode: error

import cython


def default_order[T = int, U]():
    pass


type StarredDefault[T = *int] = T


def nonlocal_type_param[T]():
    def inner():
        nonlocal T


class NonlocalInClass[T]:
    nonlocal T


def nonlocal_shadowed_type_param():
    X = 1
    def inner[X]():
        nonlocal X
    return X


class FusedMethod[T]:
    def method(self, x: cython.floating):
        pass


class ClassCell:
    type Alias = __class__

    def bound[T: __class__](self):
        return __class__

    class Base[T](__class__):
        pass


_ERRORS = """
6:27: non-default type parameter 'U' follows default type parameter
10:24: starred expression is not allowed here
15:8: nonlocal binding not allowed for type parameter 'T'
19:4: nonlocal binding not allowed for type parameter 'T'
25:8: nonlocal binding not allowed for type parameter 'X'
30:4: Fused functions are not allowed inside generic functions and classes.
35:17: '__class__' is not supported in type parameters and type aliases of a class body
37:17: '__class__' is not supported in type parameters and type aliases of a class body
40:18: '__class__' is not supported in type parameters and type aliases of a class body
"""
