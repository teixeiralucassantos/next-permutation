import random
from itertools import permutations

from next_permutation import next_permutation


class TestNextPermutation:
    def test_a_simple_ascending_sequence_has_a_next_permutation(self):
        sequence = [1, 2, 3]
        assert next_permutation(sequence) is True
        assert sequence == [1, 3, 2]

    def test_the_highest_permutation_wraps_around_to_the_lowest(self):
        sequence = [3, 2, 1]
        assert next_permutation(sequence) is False
        assert sequence == [1, 2, 3]

    def test_a_sequence_with_duplicate_values(self):
        sequence = [1, 1, 5]
        assert next_permutation(sequence) is True
        assert sequence == [1, 5, 1]

    def test_a_single_element_sequence_has_no_next_permutation(self):
        sequence = [1]
        assert next_permutation(sequence) is False
        assert sequence == [1]

    def test_a_pivot_found_deep_in_the_sequence(self):
        sequence = [1, 3, 2]
        assert next_permutation(sequence) is True
        assert sequence == [2, 1, 3]


class TestRandomStressAgainstItertoolsOrdering:
    def test_many_random_sequences_match_the_full_lexicographic_ordering(self):
        """The core correctness property: applying next_permutation
        to a sequence must produce exactly the permutation that
        comes immediately after it in the full sorted ordering of
        all permutations (as produced independently by Python's own
        itertools.permutations) - or wrap around to the lowest
        permutation when none is greater."""
        rng = random.Random(1)
        for _ in range(200):
            n = rng.randint(1, 6)
            sequence = list(range(n))
            rng.shuffle(sequence)

            all_perms = sorted(set(permutations(range(n))))
            index = all_perms.index(tuple(sequence))
            expected_has_next = index < len(all_perms) - 1
            expected_next = all_perms[index + 1] if expected_has_next else all_perms[0]

            test_sequence = list(sequence)
            got_has_next = next_permutation(test_sequence)

            assert got_has_next == expected_has_next
            assert tuple(test_sequence) == expected_next
