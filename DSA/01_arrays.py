from numpy import inf


arr = [10,20,30,40]
for value in arr:
    print(value)

for i in range(len(arr)):
    print(i, arr[i])

"""O(1)   → Jump
O(n)   → Walk
O(n²)  → Everyone meets everyone
Therefore, o(1) is fastest and o(n²) is slowest. The time complexity of an algorithm is a measure of the amount of time it takes to run as a function of the length of the input.
 It helps us understand how the algorithm scales with larger inputs."""

# ARRAY PROBLEM
# Need to check every element? -> Traversal
# Need to find/count something? -> Traversal / Hashing
# Need a pair of elements? -> Two Pointers / Hashing
# Continuous subarray/window? -> Sliding Window
# Sorted array + searching? -> Binary Search
# Find the largest number in the list[3,7,9,5]? -> Traversal

arr = [3, 5, 9, 5]


def find_max(arr):
    max_val = arr[0]
    for i in range(0, len(arr)):
        if arr[i] > max_val:
            max_val = arr[i]
    return max_val


print(find_max(arr))  # Output: 9

#Find the second largest number in the list[10,5,8,20,15]? -> Traversal
arr = [10, 5, 8, 20, 15]
def find_second_largest(arr):
    second_largest = float('-inf')
    first_largest = float('-inf')
    for i in range(len(arr)):
        if arr[i] > first_largest:
            second_largest = first_largest
            first_largest = arr[i]
        elif arr[i] > second_largest and arr[i] != first_largest:
            second_largest = arr[i]
    return second_largest

print(find_second_largest(arr))  # Output: 15



# TWO POINTERS
# Idea: keep one index at the start and one at the end, and move them towards each other.
# Each element is visited once, so it is O(n) instead of O(n²).

#Reverse the list[1,2,3,4,5] without making a new list? -> Two Pointers
arr = [1, 2, 3, 4, 5]
def reverse_array(arr):
    left = 0
    right = len(arr) - 1
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]  # swap the two ends
        left += 1
        right -= 1
    return arr

print(reverse_array(arr))  # Output: [5, 4, 3, 2, 1]
print(reverse_array([7]))  # Output: [7]
print(reverse_array([]))  # Output: []

#Find two numbers that add up to 10 in the sorted list[1,3,4,6,9]? -> Two Pointers
# The list must be sorted: moving left makes the sum bigger, moving right makes it smaller.
arr = [1, 3, 4, 6, 9]
def find_pair_with_sum(arr, target):
    left = 0
    right = len(arr) - 1
    while left < right:
        total = arr[left] + arr[right]
        if total == target:
            return [arr[left], arr[right]]
        elif total < target:
            left += 1  # sum is too small
        else:
            right -= 1  # sum is too big
    return None

print(find_pair_with_sum(arr, 10))  # Output: [1, 9]
print(find_pair_with_sum(arr, 8))  # Output: None
print(find_pair_with_sum([5], 10))  # Output: None (one number is not a pair)
print(find_pair_with_sum([], 10))  # Output: None


# SLIDING WINDOW
# Idea: when the window moves one step, add the new element and remove the old one.
# We do not add up the whole window again, so it is O(n).

#Find the largest sum of 3 elements in a row in the list[2,1,5,1,3,2]? -> Sliding Window
arr = [2, 1, 5, 1, 3, 2]
def max_window_sum(arr, k):
    if k <= 0 or k > len(arr):
        return None  # no window of this size
    window_sum = 0
    for i in range(k):
        window_sum += arr[i]  # sum of the first window
    max_sum = window_sum
    for i in range(k, len(arr)):
        window_sum += arr[i] - arr[i - k]  # add the new element, remove the old one
        if window_sum > max_sum:
            max_sum = window_sum
    return max_sum

print(max_window_sum(arr, 3))  # Output: 9 (5 + 1 + 3)
print(max_window_sum([-4, -2, -7], 2))  # Output: -6
print(max_window_sum([4], 1))  # Output: 4
print(max_window_sum([], 3))  # Output: None

#Find the length of the longest run in the list[1,2,3,1,4,5] with no repeated number? -> Sliding Window
# This window changes size: it grows on the right and shrinks on the left when a number repeats.
arr = [1, 2, 3, 1, 4, 5]
def longest_unique_run(arr):
    seen = set()  # numbers inside the window
    left = 0
    longest = 0
    for right in range(len(arr)):
        while arr[right] in seen:
            seen.remove(arr[left])
            left += 1
        seen.add(arr[right])
        if right - left + 1 > longest:
            longest = right - left + 1
    return longest

print(longest_unique_run(arr))  # Output: 5 (2, 3, 1, 4, 5)
print(longest_unique_run([2, 2, 2]))  # Output: 1
print(longest_unique_run([8]))  # Output: 1
print(longest_unique_run([]))  # Output: 0


# BINARY SEARCH
# Idea: look at the middle of a sorted list and throw away the half that cannot have the answer.
# The list halves every time, so it is O(log n), which is faster than O(n).

#Find the index of 23 in the sorted list[4,8,15,16,23,42]? -> Binary Search
arr = [4, 8, 15, 16, 23, 42]
def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1  # target is in the right half
        else:
            high = mid - 1  # target is in the left half
    return -1

print(binary_search(arr, 23))  # Output: 4
print(binary_search(arr, 10))  # Output: -1 (not in the list)
print(binary_search([5], 5))  # Output: 0
print(binary_search([], 5))  # Output: -1

#Find the first index of 2 in the sorted list[1,2,2,2,3]? -> Binary Search
# When we find the target, save the index and keep looking in the left half.
arr = [1, 2, 2, 2, 3]
def find_first_index(arr, target):
    low = 0
    high = len(arr) - 1
    first = -1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            first = mid
            high = mid - 1  # there may be an earlier one
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return first

print(find_first_index(arr, 2))  # Output: 1
print(find_first_index(arr, 4))  # Output: -1
print(find_first_index([2], 2))  # Output: 0
print(find_first_index([], 2))  # Output: -1
