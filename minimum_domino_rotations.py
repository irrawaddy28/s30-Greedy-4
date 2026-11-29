'''
1007 Minimum Domino Rotations For Equal Row
https://leetcode.com/problems/minimum-domino-rotations-for-equal-row/description/

In a row of dominoes, tops[i] and bottoms[i] represent the top and bottom halves of the ith domino. (A domino is a tile with two numbers from 1 to 6 - one on each half of the tile.)

We may rotate the ith domino, so that tops[i] and bottoms[i] swap values.

Return the minimum number of rotations so that all the values in tops are the same, or all the values in bottoms are the same.

If it cannot be done, return -1.

Example 1:
Input: tops = [2,1,2,4,2,2], bottoms = [5,2,6,2,3,2]
Output: 2
Explanation:
The first figure represents the dominoes as given by tops and bottoms: before we do any rotations.
If we rotate the second and fourth dominoes, we can make every value in the top row equal to 2, as indicated by the second figure.

Example 2:
Input: tops = [3,5,1,2,3], bottoms = [3,6,3,3,4]
Output: -1
Explanation:
In this case, it is not possible to rotate the dominoes to make one row of values equal.

Constraints:
2 <= tops.length <= 2 * 10^4
bottoms.length == tops.length
1 <= tops[i], bottoms[i] <= 6

Solution
1. Greedy-1 (easier to understand)

We use a frequency map to find a candidate target value that appears at least N times across both arrays. We then count the minimum swaps required to align that target on either row.

At the max, only two candidates from the tops/bottoms array can reach a freq count >= N. This is because len(tops) + len(bottoms) = 2N. And the successful candidate will occupy N positions of either the tops array or bottoms array to satisfy the equal row criterion (see Eg.1). It is possible that there are two candidates since they could fill the top row and bottom row (see Egs.2-4).

Eg.1
tops   = 2,1,2,4,2,2
bottom = 5,2,6,2,3,2
N = 6

candidate = 2
after rotation,
tops =   2,2,2,2,2,2
bottom = 5,1,6,4,3,2

Eg.2
tops   = 2,2,2,2,2,2
bottom = 5,5,5,5,5,5
N = 6
candidates = 2, 5

Eg.3
tops   = 2,5,2,5,2,2
bottom = 5,2,5,2,5,5
candidates = 2, 5
after rotation,
tops   = 2,2,2,2,2,2
bottom = 5,5,5,5,5,5

Eg.4
tops   = 2,2,2,5,5,5
bottom = 2,2,2,5,5,5
N = 6
candidates = 2, 5
Not possible to equalize top or bottom row even though
freq count 2 = freq count 5 = 6 (N)

Hence, the claim is that:
1. If freq count of candidate < N: then, we cannot equalize top or bottom row with this candidate
2. If freq count of candidate >= N: then, we could equalize top or bottom row
with this candidate but it is not guaranteed. Positive cases are Egs.1-3,
nagative case is Eg.4.


While building the freq count (hash map), if at any time freq_count[number] == N, we use an EARLY-BREAK logic. We break as soon as any value's count reaches N. We do not need to wait if freq count of two numbers reach N. This is because:

1. A valid target must appear on all N dominoes (requiring a total count == N).
Ref Eg.1.

2. Even if a second value could also reach N, it would require every domino to
pair those two numbers (e.g., [2, 5] and [5, 2]). In that case, aligning either
number yields the exact same minimum rotation count. Ref Eg.3.
Eg.
tops   = 2,5,2,5,2,2
bottom = 5,2,5,2,5,5
candidates = 2, 5

min rotation = min(rotate to set top row to tgt 2,
                   rotate to set bottom row to tgt 5)
             = min(2, 2) = 2

# rots to set top row to 2 = # rots to set bot row to 5 = 2
("aligning either number yields the exact same minimum rotation count")

Note:
    If a domino contains duplicate values (e.g., [2, 2], ref Eg.4), a number may prematurely reach  a count of N without appearing on every domino. The helper function safely catches his during validation and returns -1.

Time: O(N), Space: O(1)
https://youtu.be/ghAK4ONksDo?t=4487

2. Greedy-2
First, we choose tops[0] as the target

Read tops and bottoms array one index at a time and test the following conditions:

If the target is not present in both the tops[index] and bottoms[index], then it is impossible to have this target across all of tops[] or bottoms[]. Return inf.

If the target is present in tops[index] but not bottoms[index], then move target from tops to bottoms. Increment t2b_rots by 1.

If the target is not present in tops[index] but in bottoms[index], then move target from bottoms to tops. Increment b2t_rots by 1.

If the target is present in both the tops[index] and bottoms[index], then nothing to be incremented.

We find x = min(t2b_rots, b2t_rots)

Now, we choose bottoms[0] as the target and repeat the steps again.
We find y = min(t2b_rots, b2t_rots)

We finally return min(x, y)

Time: O(N), Space: O(1)
https://youtu.be/ghAK4ONksDo?t=3461

'''
from typing import List
from collections import defaultdict


def minDominoRotations_1(tops: List[int], bottoms: List[int]) -> int:
    def get_min_rotations(tgt):
        top_rots, bottom_rots = 0, 0
        for i in range(N):
            if tops[i] == tgt and bottoms[i] != tgt:
                bottom_rots += 1
            elif tops[i] != tgt and bottoms[i] == tgt:
                top_rots += 1
            elif tops[i] != tgt and bottoms[i] != tgt:
                return -1
        return min(top_rots, bottom_rots)


    if not tops or not bottoms:
        return -1

    N = len(tops)
    freq_count = defaultdict(int)
    target = -1
    for top, bottom in zip(tops, bottoms):

        freq_count[top] += 1
        if freq_count[top] == N:
            target = top
            break
            # early-break

        freq_count[bottom] += 1
        if freq_count[bottom] == N:
            target = bottom
            break

    # If no number ever reaches a freq count of N,
    # then it is not possible to have either all tops
    # or all bottoms to a single number
    if target == -1: return -1

    min_rots = get_min_rotations(target)
    return min_rots


def minDominoRotations_2(tops: List[int], bottoms: List[int]) -> int:
    if not tops or not bottoms:
        return -1

    N = len(tops)
    assert N == len(bottoms), \
           f"len(tops) ({N}) != len(bottoms) ({len(bottoms)})"

    result = [N+1, N+1]
    for ind, target in enumerate([tops[0], bottoms[0]]):
        t2b_rots = b2t_rots = 0
        for i in range(N):
            if tops[i] != target and bottoms[i] != target:
                # target doesn't exist in both tops and bottoms
                t2b_rots = b2t_rots = N+1
                break
            elif tops[i] != target: # bottoms[i] == target is guaranteed
                # target in bottoms array, move from bottoms to tops
                b2t_rots += 1
            elif bottoms[i] != target: # tops[i] == target is guaranteed
                # target in tops array, move from tops to bottoms
                t2b_rots += 1
        result[ind] = min(t2b_rots, b2t_rots)

    if min(result) == N+1:
        return -1
    return min(result)

def run_tests():
    tests = [([2,1,2,4,2,2], [5,2,6,2,3,2], 2), # move 2, cannot move 5
             ([5,2,5,2,5,2], [2,5,2,5,2,5], 3), # move either 2 or 5
             ([5,2,5,2,5,5], [2,5,2,5,2,5], 2), # move 5, cannot move 2
             ]
    for test in tests:
        tops, bottoms, ans = test[0], test[1], test[2]
        print(f"\ntops: {tops}")
        print(f"bottoms: {bottoms}")
        for method in [1]:
            if method == 1:
                min_rots = minDominoRotations_1(tops, bottoms)
            elif method == 2:
                min_rots = minDominoRotations_2(tops, bottoms)
            print(f"Method {method}: {min_rots}")
            passed = (ans == min_rots)
            assert passed == True, f"Test case failed"
            print(f"Pass: {passed}")

    print(f"\nDONE")

run_tests()
