# mode: run
# tag: pure3.13

# The CPython tests for PEP 695 are in "test_type_params.py" and
# "test_type_aliases.py".  These are the Cython-specific cases.

import functools

import cython


def wrap(function):
    @functools.wraps(function)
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


class Decorated:
    pass


def error_after_decorator():
    """
    >>> error_after_decorator()
    [True, True]
    """
    decorated = []

    def replace(function):
        decorated.append(Decorated())
        return decorated[-1]

    def define():
        @replace
        def function[T]():
            pass
        raise ValueError

    for _ in range(2):
        try:
            define()
        except ValueError:
            pass
    return [type(value) is Decorated for value in decorated]


def items(values):
    return values


async def total(values):
    return sum(values)


class SameNames:
    """
    Generic generators and coroutines do not hide a global with the same name.

    >>> list(SameNames().items([1, 2]))
    [1, 2]
    >>> SameNames().total([1, 2]).send(None)
    Traceback (most recent call last):
    StopIteration: ('Item', 3)
    >>> SameNames.total.__qualname__, SameNames.items.__qualname__
    ('SameNames.total', 'SameNames.items')
    """
    def items[Item](self, values: list[Item]):
        yield from items(values)

    async def total[Item](self, values: list[Item]):
        return Item.__name__, await total(values)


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
    >>> ClassNamespace.ListItems.__value__
    [<class 'int'>, <class 'str'>]
    >>> ClassNamespace.TupleItems.__value__
    (<class 'int'>, <class 'str'>)
    >>> ClassNamespace.LambdaDefault.__value__()
    (<class 'int'>, <class 'str'>)
    """
    type Alias = DefinedLater
    type ListItems = [item for item in Items]
    type TupleItems = tuple(item for item in Items)
    type LambdaDefault = (lambda value=Items: value)

    def method[T: DefinedLater](self):
        pass

    DefinedLater = int
    Items = (int, str)


class HiddenCell:
    """
    >>> '__classdictcell__' in HiddenCell.names
    False
    >>> HiddenCell.Alias.__value__, list(HiddenCell.__annotations__)
    (<class 'int'>, ['annotated'])
    """
    type Alias = int
    annotated: int = 1
    names = list(locals())


__private = str


class PrivateNames:
    """
    The type parameters of a nested generic class do not see the private names around it.

    >>> PrivateNames.Nested.__type_params__[0].__bound__
    <class 'str'>
    >>> PrivateNames.method.__type_params__[0].__bound__
    <class 'int'>
    """
    __private = int

    class Nested[T: __private]:
        pass

    def method[T: __private](self):
        pass


def global_generic_class():
    """
    >>> cls = global_generic_class()
    >>> cls.__qualname__, cls.method.__qualname__
    ('GlobalGeneric', 'GlobalGeneric.method')
    """
    global GlobalGeneric

    class GlobalGeneric[T]:
        def method(self):
            pass

    return GlobalGeneric


def nonlocal_in_generic_class():
    """
    >>> nonlocal_in_generic_class()
    2
    """
    value = 1

    class Generic[T]:
        nonlocal value
        value = 2

    return value


constraints = (int, str)


def starred_constraints[T: (*constraints, bytes)]():
    """
    >>> starred_constraints.__type_params__[0].__constraints__
    (<class 'int'>, <class 'str'>, <class 'bytes'>)
    """


@cython.cclass
class ExtensionTypeAlias:
    type Item = int


def extension_type_alias():
    """
    >>> extension_type_alias()
    <class 'int'>
    """
    return ExtensionTypeAlias.Item.__value__
