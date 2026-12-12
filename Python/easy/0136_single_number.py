"""
Problem: Single Number
Link: https://leetcode.com/problems/single-number/
Difficulty: Easy
Approach: Nested Loops

Description: Given a non-empty array of integers nums, every element appears twice except for one. Find that single one.

You must implement a solution with a linear runtime complexity and use only constant extra space.

 

Example 1:

Input: nums = [2,2,1]

Output: 1


Complexity:
Time:  
Space: 
"""

class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        '''
        nums.sort()
        if len(nums)==1:
            return nums[0]
        if nums[len(nums)-1]!=nums[len(nums)-2]:
            return nums[len(nums)-1]
        for i in range(0,len(nums)-1,2):
            if nums[i]!=nums[i+1]:
                return nums[i]
        '''

        # OR

        


""" 
# SOLUTION NOTES

## Approach


## Complexity
Time: 
Space:

## What I learned
- 
"""