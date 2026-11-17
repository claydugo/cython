# mode:run
# tag: class, scope

class MethodRedef(object):
    """
    >>> MethodRedef().a(5)
    7
    """

    def a(self, i):
        return i+1

    def a(self, i):
        return i+2


def make_base(items):
    class Base:
        pass
    Base.items = items
    return Base


def set_items(items):
    def decorator(cls):
        cls.items = items
        return cls
    return decorator


@set_items([i * 2 for i in range(3)])
class ListCompInDecorator:
    """
    >>> ListCompInDecorator.items
    [0, 2, 4]
    """


class ListCompInBases(make_base([i * 2 for i in range(3)])):
    """
    >>> ListCompInBases.items
    [0, 2, 4]
    """


class GenExprInBases(make_base(tuple(i * 2 for i in range(3)))):
    """
    >>> GenExprInBases.items
    (0, 2, 4)
    """


def comprehension_in_nested_class_bases(value):
    """
    >>> comprehension_in_nested_class_bases(3).items
    [3, 3]
    """
    class Inner(make_base([value for _ in range(2)])):
        pass
    return Inner
