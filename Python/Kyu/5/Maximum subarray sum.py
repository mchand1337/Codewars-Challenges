def max_sequence(arr):
    """
    
    The maximum sum subarray problem consists in finding the maximum sum of a contiguous subsequence in an array or list of integers:

    For example:

    Input: [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    Output: 6 (Sum of [4, -1, 2, 1])

    Easy case is when the list is made up of only positive numbers: the maximum sum is the sum of the whole array.
    If the list is made up of only negative numbers, return 0.
    Your solution should be fast, it will be tested on very large arrays so slow solutions will time out.
    Empty list is considered to have zero greatest sum. Note that the empty list or array is also a valid sublist/subarray.
    
    """

    current_sum = 0
    max_sum = 0

    all_positive = True
    all_negative = True

    for i in arr:
        if type(i) is not int or i == 0:
            all_positive = False
            all_negative = False
        elif i < 0:
            all_positive = False
        elif i > 0:
            all_negative = False

    if all_positive:
        return sum(arr)
    elif all_negative:
        return 0

    for i in arr:
        current_sum += i
        if i > current_sum:
            current_sum = i
        if current_sum > max_sum:
            max_sum = current_sum

    return max_sum

arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

print(max_sequence(arr))

# max_array = []
# current_sum = 0
# max_sum = 0

# all_positive = True
# all_negative = True

# for i in arr:
#     if type(i) is not int or i == 0:
#         all_positive = False
#         all_negative = False
#     elif i < 0:
#         all_pos = False
#     elif i > 0:
#         all_neg = False

# if all_positive:
#     print(sum(arr))
# elif all_negative:
#     print(0)

# for i in arr:
#     max_array.append(i)
#     print(f"1st max_array = {max_array}")
#     current_sum = sum(max_array)
#     print(f"1st current_sum = {max_sum}")
#     if i+1 > current_sum:
#         max_array = []
#         max_array.append(i)
#         print(f"reset = {max_array}")
#         current_sum = sum(max_array)
#         print(f"reset current_sum = {max_sum} ")
#     if current_sum > max_sum:
#         max_sum = current_sum

# print(max_sum)