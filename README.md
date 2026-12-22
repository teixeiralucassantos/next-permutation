# next-permutation

The next lexicographically greater permutation of a sequence,
rearranged in-place, built entirely from scratch via the standard
pivot-and-suffix-reverse algorithm.

## Decisions worth knowing

- **The longest non-increasing suffix (scanning from the right)
  is already in its highest possible arrangement** and cannot be
  improved by rearranging it alone - the only way to get a larger
  permutation is to increase some element just before it (the
  "pivot," the first index from the right where the sequence
  stops being non-increasing) and then arrange everything after it
  as small as possible.
- **The pivot's replacement is found by scanning from the right
  for the first element greater than it** - since the suffix is
  non-increasing, the first such element encountered scanning
  right-to-left is also the *smallest* element in the suffix that
  is still greater than the pivot, which is exactly the smallest
  possible increase.
- **After swapping, the suffix is reversed, not re-sorted** -
  swapping preserves the suffix's non-increasing order (a subtlety
  worth noting, not immediately obvious), so a simple reversal is
  enough to turn it into non-decreasing order, its lowest possible
  arrangement, without needing an actual sort.
- **No permutation exists when the entire sequence is
  non-increasing** (the pivot search runs off the front) - in that
  case the function reverses the whole sequence into ascending
  order and returns `False`, matching the conventional "wrap
  around to the lowest permutation" behavior.

## Usage

```python
from next_permutation import next_permutation

seq = [1, 2, 3]
next_permutation(seq)  # True, seq is now [1, 3, 2]

seq2 = [3, 2, 1]
next_permutation(seq2)  # False (highest already), seq2 wraps to [1, 2, 3]
```

## Tests

`pytest` (6 tests) plus an end-to-end demo: walking through every
permutation of a 4-element sequence by repeated calls, the classic
cases, duplicate values, and 200 random sequences matched against
the full lexicographic ordering produced independently by Python's
own `itertools.permutations`.

- `test_many_random_sequences_match_the_full_lexicographic_ordering`
  is the strongest available correctness check - confirming the
  pivot-and-reverse algorithm's result is exactly the permutation
  that comes immediately after the input in the complete sorted
  ordering of all permutations.

## Known limitations

- Mutates its argument in-place and returns only a boolean (not
  the sequence itself), matching the classic in-place convention;
  a caller wanting a non-mutating version would need to pass a
  copy explicitly.
- Elements need only support `<=` comparison; the function makes
  no assumption about uniqueness, so duplicate values are handled
  correctly but do reduce the number of distinct permutations
  reachable.
