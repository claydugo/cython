# mode:run
# tag: class, scope
# cython: language_level=3

scope_value = 1
scope_items = (1,)


class ComprehensionsSkipClassScope:
    """
    >>> ComprehensionsSkipClassScope.listcomp
    [1]
    >>> ComprehensionsSkipClassScope.setcomp
    {1}
    >>> ComprehensionsSkipClassScope.dictcomp
    {1: 1}
    >>> ComprehensionsSkipClassScope.genexpr
    [1]
    >>> ComprehensionsSkipClassScope.nested
    [[1]]
    >>> ComprehensionsSkipClassScope.outermost_iterable
    [1, 1]
    >>> ComprehensionsSkipClassScope.inner_iterable
    [1]
    >>> ComprehensionsSkipClassScope.lambda_result
    [1]
    """
    scope_value = 2
    scope_items = (1, 2)
    listcomp = [scope_value for a in (1,)]
    setcomp = {scope_value for b in (1,)}
    dictcomp = {scope_value: scope_value for c in (1,)}
    genexpr = list(scope_value for d in (1,))
    nested = [[scope_value for e in (1,)] for f in (1,)]
    outermost_iterable = [1 for g in range(len(scope_items))]
    inner_iterable = [1 for i in (1,) for h in range(len(scope_items))]
    lambda_result = [(lambda: scope_value)() for j in (1,)]


def comprehension_skips_class_scope_in_function():
    """
    >>> comprehension_skips_class_scope_in_function().listcomp
    [3]
    """
    scope_value = 3

    class Local:
        scope_value = 4
        listcomp = [scope_value for a in (1,)]

    return Local


__private_value = 'unmangled'
_PrivateNames__private_value = 'mangled'


class PrivateNames:
    """
    >>> PrivateNames.listcomp, PrivateNames.genexpr
    (['mangled'], ['mangled'])
    """
    listcomp = [__private_value for _ in (1,)]
    genexpr = list(__private_value for _ in (1,))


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
