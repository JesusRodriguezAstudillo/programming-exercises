"""
Problem:

Given a list of numbers and a number `k`, return whether any two numbers from the list add up to `k`.
For example, given `[10, 15, 3, 7]` and `k` of `17`, return true since `10 + 7` is `17`.

Optimal Solution:

Is to know whether the complement of the target minus the current inspected value has already been seen
For example, take 17 - 10 and check from a set if 7 is in that set

Algorithm:

for value in list
    calculate complement

    check if complement is in set
        return true if complement is in set

    otherwise add complement to set
"""

k = 17

arr = [10, 15, 3, 7]

for index, value in enumerate(arr):
    for sub_index, sub_value in enumerate(arr[index+1:]):
        if (value + sub_value) == k:
            print(True)
            break
