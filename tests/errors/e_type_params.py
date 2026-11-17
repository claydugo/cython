# mode: error

import cython


@cython.cfunc
def cfunc[T]():
    pass


@cython.cclass
class CClass[T]:
    pass


@cython.cclass
class CClassWithMethod:
    def method[T](self):
        pass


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


def fused[T](x: cython.floating):
    pass


def pxd_function[T](x):
    pass


class PxdClass[T]:
    pass


_ERRORS = """
7:9: Type parameters are not allowed on cdef or cpdef functions
12:12: Type parameters are not allowed on extension types
18:14: Type parameters are not allowed on methods of extension types
22:27: non-default type parameter 'U' follows default type parameter
26:24: starred expression is not allowed here
31:8: nonlocal binding not allowed for type parameter 'T'
35:4: nonlocal binding not allowed for type parameter 'T'
41:8: nonlocal binding not allowed for type parameter 'X'
45:0: Type parameters are not allowed on fused functions
49:16: Type parameters are not allowed on cdef or cpdef functions
53:14: Type parameters are not allowed on extension types
"""
