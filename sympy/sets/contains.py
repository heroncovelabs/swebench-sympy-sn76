from sympy.core import S
from sympy.core.relational import Eq, Ne
from sympy.logic.boolalg import BooleanFunction
from sympy.utilities.misc import func_name
from .sets import Set


class Contains(BooleanFunction):
    """
    Asserts that x is an element of the set S.

    Examples
    ========

    >>> from sympy import Symbol, Integer, S, Contains
    >>> Contains(Integer(2), S.Integers)
    True
    >>> Contains(Integer(-2), S.Naturals)
    False
    >>> i = Symbol('i', integer=True)
    >>> Contains(i, S.Naturals)
    Contains(i, Naturals)

    References
    ==========

    .. [1] https://en.wikipedia.org/wiki/Element_%28mathematics%29
    """
    @classmethod
    def eval(cls, x, s):

        if not isinstance(s, Set):
            raise TypeError('expecting Set, not %s' % func_name(s))

        ret = s.contains(x)
        if not isinstance(ret, Contains) and (
                ret in (S.true, S.false) or isinstance(ret, Set)):
            return ret

    @property
    def binary_symbols(self):
        return set().union(*[i.binary_symbols
            for i in self.args[1].args
            if i.is_Boolean or i.is_Symbol or
            isinstance(i, (Eq, Ne))])

    def as_set(self):
        """
        Rewrite ``Contains(x, s)`` as the set of values of ``x`` for
        which it is true, i.e. ``s`` itself.

        Examples
        ========

        >>> from sympy import Symbol, S, Contains, Interval
        >>> x = Symbol('x')
        >>> Contains(x, S.Reals).as_set()
        Reals
        >>> Contains(x, Interval(0, 1)).as_set()
        Interval(0, 1)

        """
        x, s = self.args
        if not x.is_Symbol or x in s.free_symbols:
            raise NotImplementedError(
                'as_set is only implemented for a Symbol not '
                'appearing in the set')
        return s
