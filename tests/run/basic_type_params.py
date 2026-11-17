# mode: run
# tag: pure3.13

# The CPython tests for PEP 695 are in "test_type_params.py" and
# "test_type_aliases.py".  These are the Cython-specific cases.

import cython


def wrap(function):
    def wrapper(n):
        return 'wrapped', function(n)
    return wrapper


@wrap
def decorated[T](n):
    """
    The name in the body is the decorated function, not the function of the annotation scope.

    >>> decorated(1)
    ('wrapped', ('wrapped', 0))
    """
    return 0 if n == 0 else decorated(n - 1)


def builtin_type_default[T](kind=str, *, other=int):
    """
    >>> builtin_type_default()
    (<class 'str'>, <class 'int'>)
    """
    return kind, other


def typed[T](n: cython.int = len("abcd")) -> cython.int:
    """
    >>> typed(), typed.__doc__ is not None
    (6, True)
    """
    total: cython.int = 0
    i: cython.int
    with cython.nogil:
        for i in range(n):
            total += i
    return total


class Counter[T]:
    """
    >>> Counter().increment()
    (1, True)
    """
    count = 0

    def increment(self):
        def read():
            return self.count
        self.count += 1
        return read(), __class__ is Counter


class ClassNamespace:
    """
    >>> ClassNamespace.Alias.__value__
    <class 'int'>
    >>> ClassNamespace.method.__type_params__[0].__bound__
    <class 'int'>
    """
    type Alias = DefinedLater

    def method[T: DefinedLater](self):
        pass

    DefinedLater = int
