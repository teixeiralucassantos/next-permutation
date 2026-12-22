"""The next lexicographically greater permutation of a sequence,
rearranged in-place, built from scratch via the standard
pivot-and-suffix-reverse algorithm: find where the sequence stops
being non-increasing from the right (the pivot), swap it with the
smallest suffix element still larger than it, then reverse the
suffix to put it into its lowest possible order."""

from __future__ import annotations

__all__ = ["next_permutation"]


def next_permutation(sequence: list[int]) -> bool:
    """Rearranges `sequence` in-place into the next
    lexicographically greater permutation of its elements. Returns
    `True` if such a permutation exists, or `False` if `sequence`
    was already the highest possible permutation (entirely
    non-increasing) - in the `False` case, `sequence` is instead
    rearranged into the lowest possible permutation (ascending
    order), matching the standard convention of "wrapping around."

    Scanning from the right, the longest non-increasing suffix is
    already in its highest possible arrangement and cannot be
    improved by rearranging it alone - the only way to get a
    lexicographically larger permutation is to increase some
    element just before that suffix (the "pivot," the first index
    from the right where the sequence stops being non-increasing)
    and then arrange everything after it as small as possible. The
    smallest replacement for the pivot that is still larger than
    it, found by again scanning from the right (since the suffix
    is non-increasing, the first element found greater than the
    pivot is also the smallest such element), is swapped in; the
    suffix - still non-increasing after the swap - is then
    reversed to become non-decreasing, its lowest possible order.
    """
    n = len(sequence)
    pivot = n - 2
    while pivot >= 0 and sequence[pivot] >= sequence[pivot + 1]:
        pivot -= 1

    if pivot < 0:
        sequence.reverse()
        return False

    successor = n - 1
    while sequence[successor] <= sequence[pivot]:
        successor -= 1

    sequence[pivot], sequence[successor] = sequence[successor], sequence[pivot]
    sequence[pivot + 1 :] = reversed(sequence[pivot + 1 :])
    return True
