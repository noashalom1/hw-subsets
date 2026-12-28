"""
Homework assignment: sorted subset sums.

An iterator that generates all the subset-sums of a given sequence of numbers,
in increasing order, without generating all the subsets in advance.

Author: NOA PATITO
Since : 2026-08
"""

from heapq import heappush, heappop


class SortedSubsetSums:
    """
    An iterator over all the sums of subsets of a given sequence of non-negative numbers,
    in increasing order.

    The iterator is "lazy": it does not construct the list of all subsets (there are 2**n of them),
    and it does not sort anything at the end - it generates the sums in increasing order from the start.
    Only the sums that are actually asked for are computed.

    The class implements the iterator protocol - __iter__ and __next__ -
    exactly like the RangeIterator example of the lecture.

    >>> iterator = SortedSubsetSums([1, 2, 4])
    >>> next(iterator)
    0
    >>> next(iterator)
    1
    >>> next(iterator)
    2
    >>> iterator
    SortedSubsetSums([1, 2, 4])

    An iterator remembers its own state, so it continues from where it stopped:

    >>> list(iterator)
    [3, 4, 5, 6, 7]
    >>> list(iterator)
    []

    ### HOW IT WORKS

    The elements are sorted in increasing order: a[0] <= a[1] <= ... <= a[n-1].
    Every subset is represented by a state:  (sum-of-the-subset, index-of-its-largest-element).
    The empty subset is the state (0, -1).

    Each state (s,i) has exactly two "neighbors" - the states that are generated from it:
      1. adding the next element:            (s + a[i+1],          i+1)
      2. replacing the last element by it:   (s - a[i] + a[i+1],   i+1)

    Every subset is reachable from the empty subset by exactly one path,
    so every subset is generated exactly once (no duplicates and no missing subsets).
    Since the elements are sorted and non-negative, both neighbors are >= their parent:
    therefore a min-heap over the states returns the sums in increasing order.

    The neighbors of a state are generated only when that state is popped -
    just like the lazy neighbor-generation of lazy_dfs in the lecture.
    """

    def __init__(self, numbers):
        """
        Initialize the iterator on the given sequence of non-negative numbers.
        The elements are sorted, so that the input may be given in any order.
        """
        self.elements = sorted(numbers)
        # The heap contains states of the form (subset_sum, index_of_largest_element).
        # It starts with a single state - the empty subset, whose sum is 0.
        self.heap = [(0, -1)]

    def __iter__(self):
        """
        An iterator returns itself, so that it can be used in a "for" loop.

        >>> iterator = SortedSubsetSums([2, 3])
        >>> iter(iterator) is iterator
        True
        >>> for total in iterator: print(total, end=", ")   # doctest: +NORMALIZE_WHITESPACE
        0, 2, 3, 5,
        """
        return self

    def __next__(self):
        """
        Return the next subset-sum, in increasing order.
        Raise StopIteration when all the 2**n subsets have been generated.

        >>> iterator = SortedSubsetSums([])
        >>> next(iterator)
        0
        >>> next(iterator)
        Traceback (most recent call last):
          ...
        StopIteration
        """
        if len(self.heap) == 0:
            raise StopIteration
        current_sum, last_index = heappop(self.heap)
        next_index = last_index + 1
        if next_index < len(self.elements):
            next_element = self.elements[next_index]
            # Neighbor 1: add the next element to the current subset.
            heappush(self.heap, (current_sum + next_element, next_index))
            # Neighbor 2: replace the last element of the current subset by the next element.
            # The empty subset (last_index==-1) has no last element to replace.
            if last_index >= 0:
                heappush(self.heap, (current_sum - self.elements[last_index] + next_element, next_index))
        return current_sum

    def __repr__(self):
        """
        An unambiguous representation, from which the object can be re-created by eval.

        >>> eval(repr(SortedSubsetSums([4, 1, 3])))
        SortedSubsetSums([1, 3, 4])
        """
        return f"SortedSubsetSums({self.elements!r})"


def sorted_subset_sums(numbers):
    """
    Return an iterator over all the sums of subsets of the given sequence of non-negative numbers,
    in increasing order.

    >>> from itertools import takewhile, islice
    >>> for i in sorted_subset_sums([1,2,4]): print(i, end=", ")   # doctest: +NORMALIZE_WHITESPACE
    0, 1, 2, 3, 4, 5, 6, 7,

    >>> list(sorted_subset_sums([1,2,3]))
    [0, 1, 2, 3, 3, 4, 5, 6]

    >>> list(sorted_subset_sums([2,3,4]))
    [0, 2, 3, 4, 5, 6, 7, 9]

    >>> list(islice(sorted_subset_sums(range(100)),5))
    [0, 0, 1, 1, 2]

    >>> list(takewhile(lambda x:x<=6, sorted_subset_sums(range(1,100))))
    [0, 1, 2, 3, 3, 4, 4, 5, 5, 5, 6, 6, 6, 6]

    >>> list(zip(range(5), sorted_subset_sums(range(100))))
    [(0, 0), (1, 0), (2, 1), (3, 1), (4, 2)]

    >>> len(list(takewhile(lambda x:x<=1000, sorted_subset_sums(list(range(90,100)) + list(range(920,1000))))))
    1104

    The empty set has a single subset - the empty subset:

    >>> list(sorted_subset_sums([]))
    [0]
    >>> list(sorted_subset_sums([5]))
    [0, 5]

    The input may be given in any order, and may contain non-integers:

    >>> list(sorted_subset_sums([4,1,3]))
    [0, 1, 3, 4, 4, 5, 7, 8]
    >>> list(sorted_subset_sums([0.5, 1.5]))
    [0, 0.5, 1.5, 2.0]

    Only the sums that are asked for are computed, so a huge input is not a problem:

    >>> list(islice(sorted_subset_sums(range(1000000)), 6))
    [0, 0, 1, 1, 2, 2]
    """
    return SortedSubsetSums(numbers)


if __name__ == '__main__':
    import doctest
    print(doctest.testmod())

    # Run a single testcase from testcases.txt, for example:
    #    islice(sorted_subset_sums(range(100)),5)
    from itertools import takewhile, islice
    expression = input("Enter an expression, e.g. sorted_subset_sums([1,2,4]): ")
    if expression:
        for i in eval(expression):
            print(i, end=", ")
