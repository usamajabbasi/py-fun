class Recursion:

    # store lists as class variables
    numbers = [ 9, 4, 8, 10, 2, 4, 8, 3, 14, 4, 8]

    numb_2 = [  8, 10, 2, 14, 4]

    numb_3 = [  260, 720, 225, 179, 101, 767, 167, 200, 157, 289,
                318, 303, 153, 290, 201, 594, 457, 607, 592, 246
    ]
    numb_4 = [  260, 720, 225, 179, 101, 767, 167, 200, 157, 289,
                318, 303, 153, 290, 201, 594, 457, 607, 592, 246,
                132, 135, 584, 432, 591, 204, 417, 405, 362, 658,
                136, 751, 583, 536, 293, 493, 431, 780, 563, 703,
                400, 618, 397, 320, 513, 708, 319, 317, 685, 347,
                758, 439, 145, 378, 158, 384, 551, 110, 408, 648,
                847, 498,  50,  19,     # 64 numbers
    ]


    def __init__(self):
        """
        Constructor.
        """

    def sum(self, _numbers) -> int:
        """
        Return sum of numbers using recursion.
        Follow steps:
        1. Return 0 for an empty list of numbers.
        2. Split the problem by removing the first number `n1` from the list leaving `r` as remaining list (sub-problem).
        3. Invoke `sum(r)` recursively on the remaining list.
        4. Combine the result for the sub-problem with the first number `n1`: `return n1 + sum(r)`.
        """
        if not _numbers:
            return 0
        return _numbers[0] + self.sum(_numbers[1:])


    def fib(self, _n) -> int:
        """
        Return value of n-th Fibonacci number.
        - input: n=8
        - output: 21
        """
        if _n < 2:
            return _n
        return self.fib(_n - 1) + self.fib(_n - 2)


    def fib_memo(self, _n, memo=None) -> int:
        """
        Return value of n-th Fibonacci number using memoization.
        - input: n=8
        - output: 21
        """
        if memo is None:
            memo = {}
        if _n in memo:
            return memo[_n]
        if _n < 2:
            return _n
        memo[_n] = self.fib_memo(_n - 1, memo) + self.fib_memo(_n - 2, memo)
        return memo[_n]


    def fib_gen(self, _n):
        """
        Return a generator object that yields two lists, one with n and the
        other with corresponding fib(n).
        input: n=16
        output: generator object that produces:
        .. code-block:: ([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16],
        .. code-block::  [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987])
        """
        yield (list(range(_n + 1)), [self.fib_memo(i) for i in range(_n + 1)])


    def perm(self, _numbers) -> list:
        """
        Return permutation (all possible arrangements) for a given input list.
        - input: [1, 2, 3]
        - output: [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
        """
        if len(_numbers) < 2:
            return [_numbers[:]]
        result = []
        for index, number in enumerate(_numbers):
            remainder = _numbers[:index] + _numbers[index + 1:]
            result.extend([[number] + permutation for permutation in self.perm(remainder)])
        return result


    def pset(self, _numbers) -> list:
        """
        Return powerset (set of all subsets) for a given input list.
        - input: [1, 2, 3]
        - output: powerset, [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
        """
        if not _numbers:
            return [[]]
        subsets = self.pset(_numbers[1:])
        return subsets + [[_numbers[0]] + subset for subset in subsets]


    def find(self, _numbers, match_func) -> list:
        """
        Return list of elements n for which match_func(n) evaluates True.
        """
        if not _numbers:
            return []
        matches = [number for number in _numbers[:1] if match_func(number)]
        return matches + self.find(_numbers[1:], match_func)


    def find_adjacent(self, pair, _numbers, _i=0) -> list:
        """
        Return list of indexes of adjacent numbers in _numbers.
        """
        if _i >= len(_numbers) - 1:
            return []
        matches = [_i] if _numbers[_i:_i + 2] == pair else []
        return matches + self.find_adjacent(pair, _numbers, _i + 1)


    def find_pairs(self, n, _numbers) -> list:
        """
        Return list of pairs from _numbers that add to n,
        any pair, any order, no duplicates.
        """
        if len(_numbers) < 2:
            return []
        first = _numbers[0]
        matches = [sorted([first, number]) for number in _numbers[1:] if first + number == n]
        pairs = matches + self.find_pairs(n, _numbers[1:])
        return [list(pair) for pair in dict.fromkeys(tuple(pair) for pair in pairs)]


    def find_all_sums(self, n, _numbers) -> list:
        """
        Return all combinations of numbers in _numbers that add to n,
        (any pair, any order, no duplicates).
        """
        # A depth-first include/exclude search prunes branches whose remaining
        # values cannot reach the target. Sorting also makes result order stable.
        numbers = sorted(_numbers)
        results = []
        seen = set()

        def search(index, remaining, chosen):
            if remaining == 0:
                key = tuple(chosen)
                if key not in seen and chosen:
                    seen.add(key)
                    results.append(chosen[:])
                return
            if index == len(numbers) or remaining < 0:
                return
            if sum(numbers[index:]) < remaining:
                return
            value = numbers[index]
            search(index + 1, remaining - value, chosen + [value])
            search(index + 1, remaining, chosen)

        search(0, n, [])
        return results
