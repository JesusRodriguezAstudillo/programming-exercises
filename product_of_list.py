"""
Challange:
Given an array of integers, return a new array such that each element at index `i` of the new array is the product of all the numbers in the original array except the one at `i`.
For example, if our input was `[1, 2, 3, 4, 5]`, the expected output would be `[120, 60, 40, 30, 24]`. If our input was `[3, 2, 1]`, the expected output would be `[2, 3, 6]`.

Optimal Solution:
The optimal solution is to calculate iterate over the list and calculate all values to the left as you go.
Then, in another loop calculate all the values to right as you go.

Algorithm:
for item in list
    calculate the value of all items to the left skipping the first value

for item in list in reverse order
    calculate the products of all items to the right

"""


arr = [2,4,6]
results = []

for index, value in enumerate(arr):
    total = 1
    for sub_index, sub_value in enumerate(arr):
        if sub_index != index:
            total *= sub_value

    results.append(total)

print(results)


# Optimal solution
length = len(arr)
results = [1] * length

for i in range(1, length):
    results[i] = results[i-1] * arr[i-1]

product = 1
# iterate over the array in reverse
# calculate the product of the current element
for i in range(length -1, -1, -1):
    results[i] *= product
    product *= arr[i] # calculat the next value

print(results)