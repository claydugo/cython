# mode: run
# tag: warnings, pure3.12

import cython


@cython.cfunc
def cfunc[T](x):
    return x


@cython.ccall
def ccall[T](x):
    """
    >>> ccall(1)
    1
    """
    return cfunc(x)


@cython.cclass
class CClass[T]:
    """
    >>> CClass().method(2)
    2
    """
    def method[U](self, x):
        return x


@cython.warn.pep695(False)
@cython.ccall
def no_warning[T](x):
    """
    >>> no_warning(3)
    3
    """
    return x


def pxd_function[T](x):
    """
    >>> pxd_function(4)
    4
    """
    return x


class PxdClass[T]:
    """
    >>> type(PxdClass()).__name__
    'PxdClass'
    """


_WARNINGS = """
8:9: Type parameters of cdef functions are ignored by Cython.
12:0: 'ccall' redeclared
13:9: Type parameters of cpdef functions are ignored by Cython.
22:12: Type parameters of extension types are ignored by Cython.
27:14: Type parameters of extension type methods are ignored by Cython.
31:0: 'no_warning' redeclared
41:0: 'pxd_function' redeclared
41:16: Type parameters of cpdef functions are ignored by Cython.
49:14: Type parameters of extension types are ignored by Cython.
"""
