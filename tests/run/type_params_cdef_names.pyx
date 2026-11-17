# mode: run
# tag: pep695

cimport cpython.datetime
from cpython.datetime cimport datetime

cdef object number = int


class CNames:
    """
    PEP 695 expressions in a class body find names that only exist in C.

    >>> CNames.Cimported.__value__
    <class 'datetime.datetime'>
    >>> CNames.CimportedModule.__value__
    <class 'datetime.date'>
    >>> CNames.method.__type_params__[0].__bound__
    <class 'int'>
    """
    type Cimported = datetime
    type CimportedModule = cpython.datetime.date

    def method[T: number](self):
        pass
