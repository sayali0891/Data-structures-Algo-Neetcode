"""
Given an array of integers nums, return the length of the longest consecutive sequence of elements that can be formed.

A consecutive sequence is a sequence of elements in which each element is exactly 1 greater than the previous element. The elements do not have to be consecutive in the original array.

You must write an algorithm that runs in O(n) time.

Example,

Input: nums = [2,20,4,10,3,4,5]

Output: 4
"""

def longestConsequetive(nums: list[int]) -> int:
    numSet = set(nums)
    longest = 0
    print(numSet)

    for n in nums:
        if (n - 1) not in numSet:       # check if its a start of seq
            length = 0
            while (n + length) in numSet:
                length = length + 1
            # print(length)   # 4 1 1
            longest = max(length, longest)
    return longest


if __name__ == "__main__":
    nums = [2,20,100,4,10,3,4,5]
    print(longestConsequetive(nums))
