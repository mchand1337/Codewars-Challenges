def two_sum(numbers, target):

    """

    Write a function that takes an array of numbers (integers for the tests) and a target number. 
    It should find two different items in the array that, when added together, give the target value. 
    The indexes of these items should then be returned in a tuple / list (depending on your language) like so: (index1, index2).

    For the purposes of this kata, some tests may have multiple answers; any valid solutions will be accepted.

    The input will always be valid (numbers will be an array of length 2 or greater, and all of the items will be positive or negative integers; 
    target will always be the sum of two different items from that array).

    Based on: https://leetcode.com/problems/two-sum/

    two_sum([1, 2, 3], 4) # returns (0, 2) or (2, 0)
    two_sum([3, 2, 4], 6) # returns (1, 2) or (2, 1)


    for i in the list:
        check value and index:
        record the value and index
        


    """

    numbers_len = len(numbers)

    for i, j in enumerate(numbers):
        index_after = i+1
        for index_after in range(index_after, numbers_len):
            value = j + numbers[index_after]
            if value == target:
                valid_pairs = (i, index_after)

    return valid_pairs

numbers = [3,2,4]
target = 6

print(two_sum(numbers, target))


##### TEST CODE #####


# numbers = [1,2,3]
# target = 4

# numbers_len = len(numbers)

# # for i position and i value in numbers
# #     if i value and i+1 value = target:
# #         record the position in a list


# for i, j in enumerate(numbers):
#     print(f"pos: {i}, value: {j}")
#     index_after = i+1
#     for index_after in range(index_after, numbers_len):
#         value = j + numbers[index_after]
#         print(value)
#         if value == target:
#            valid_pairs = (i,index_after)
# print(valid_pairs)






