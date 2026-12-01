"""
Products of Array Except Self

Given an integer array nums, return an array output where output[i] is the product of all the elements of nums except nums[i].

Each product is guaranteed to fit in a 32-bit integer.

Follow-up: Could you solve it in O(n) time without using the division operation?
"""

# This func uses only 1 list directly the output list
def prod_of_arr(nums: list[int]) -> list[int] :
    result = [1] * len(nums)

    prefix = 1
    for i in range(len(nums)):
        result[i] = prefix
        prefix = prefix * nums[i]

    postfix = 1
    for i in range(len(nums) - 1, -1, -1):
        result[i] = result[i] * postfix
        postfix = postfix * nums[i]

    return result
    # The time complexity is O(n) and the space/memory complexity is also O(1).

# This func maintains 3 lists : prefix and postfix & 1 output list
def two_lists(nums : list[int]) -> list[int]:
    prefix = []
    postfix: list[int] = [1] * len(nums)
    result = []

    if len(nums) <= 1:
        return [1] * len(nums)


    for index, num in enumerate(nums):
        if index == 0 : 
            prefix.append(1 * num)
        else : 
            prevVal = prefix[index - 1]
            prefix.append(num * prevVal)
    print(f"prefix list : {prefix}")

    for index, num in zip(range(len(nums)-1, -1, -1), reversed(nums)):
        # print(f"Item {index}: {num}")
        if index == len(nums) - 1: 
            postfix[index] = 1 * num
        else : 
            postVal = postfix[index + 1]
            postfix[index] = postVal * num
    print(f"postfix list : {postfix}")

    for i in range(len(nums)):
        if i == 0 :
           product = 1 * postfix[i + 1]
        elif i == len(nums) - 1:
            product = 1 * prefix[i - 1]
        else : 
            product = prefix[i - 1] * postfix[i + 1]

        result.append(product) 
    return result
    # The time complexity is O(n) and the space complexity is also O(n).

def simple_prod(nums : list[int]) -> list[int]:
    result: list[int] = []

    for i in range(len(nums)):
        mult = 1

        for index, num in enumerate(nums):
            if index != i :
                mult = mult * num

        result.append(mult)

    return result
    # The time complexity of this function is O(n^2)


if __name__ == "__main__":
    nums = [1,2,3,4]
    print(f"Result : {prod_of_arr(nums)}")