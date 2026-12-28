import pytest
from subsets import sorted_subset_sums
from testcases import parse_testcases

testcases = parse_testcases("testcases.txt")

def run_testcase(input:str):
    from itertools import takewhile, islice
    output = ""
    for i in eval(input):
        output += f"{i}, "
    output = output[:-2]  # remove last comma
    return output

@pytest.mark.parametrize("testcase", testcases, ids=[testcase["name"] for testcase in testcases])
def test_cases(testcase):
    actual_output = run_testcase(testcase["input"])
    assert actual_output == testcase["output"], f"Expected {testcase['output']}, got {actual_output}"


### My new tests:

from itertools import combinations, islice, takewhile
import random, time


def test_small_sets():
    """The smallest possible inputs."""
    assert list(sorted_subset_sums([])) == [0]           # only the empty subset
    assert list(sorted_subset_sums([5])) == [0, 5]
    assert list(sorted_subset_sums([1, 2])) == [0, 1, 2, 3]


def test_unsorted_input():
    """The input may be given in any order."""
    assert list(sorted_subset_sums([4, 1, 3])) == list(sorted_subset_sums([1, 3, 4]))
    assert list(sorted_subset_sums([3, 1, 2])) == [0, 1, 2, 3, 3, 4, 5, 6]


def test_number_of_sums():
    """A set of n elements has exactly 2**n subsets."""
    for n in range(8):
        assert len(list(sorted_subset_sums(range(1, n+1)))) == 2**n


def test_output_is_sorted():
    """The output must be non-decreasing, for any input."""
    for _ in range(20):
        numbers = random.sample(range(1, 1000), 10)
        sums = list(sorted_subset_sums(numbers))
        assert sums == sorted(sums)


def test_against_brute_force():
    """Compare with a brute-force computation of all the subsets."""
    for _ in range(20):
        numbers = random.sample(range(1, 100), 8)
        brute_force = sorted(
            sum(subset)
            for size in range(len(numbers)+1)
            for subset in combinations(numbers, size))
        assert list(sorted_subset_sums(numbers)) == brute_force


def test_non_integers():
    """The algorithm works on any non-negative numbers, not only integers."""
    assert list(sorted_subset_sums([0.5, 1.5])) == [0, 0.5, 1.5, 2.0]
    assert list(sorted_subset_sums([1, 0.25])) == [0, 0.25, 1, 1.25]


def test_laziness():
    """
    Only the required sums are generated - a huge input must return immediately,
    although it has 2**1000000 subsets.
    """
    start = time.perf_counter()
    assert list(islice(sorted_subset_sums(range(10**6)), 6)) == [0, 0, 1, 1, 2, 2]
    assert list(takewhile(lambda x: x <= 2, sorted_subset_sums(range(10**6)))) == [0, 0, 1, 1, 2, 2]
    assert time.perf_counter() - start < 5    # a non-lazy solution would never finish


def test_iterator_protocol():
    """The returned object is an iterator: it has __iter__ and __next__, and it remembers its state."""
    iterator = sorted_subset_sums([1, 2, 4])
    assert iter(iterator) is iterator
    assert next(iterator) == 0
    assert next(iterator) == 1
    assert list(iterator) == [2, 3, 4, 5, 6, 7]     # continues from where it stopped
    assert list(iterator) == []                     # an exhausted iterator gives nothing
    with pytest.raises(StopIteration):
        next(iterator)


def test_independent_iterators():
    """Two iterators over the same input do not interfere with each other."""
    first = sorted_subset_sums([1, 2, 4])
    second = sorted_subset_sums([1, 2, 4])
    next(first)
    assert next(second) == 0
    assert list(first) == list(sorted_subset_sums([1, 2, 4]))[1:]
