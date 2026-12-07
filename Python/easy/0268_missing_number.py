"""
Problem: Missing Number
Link: https://leetcode.com/problems/missing-number/
Difficulty: Easy
Approach: Reduce method

Description: Given an array nums containing n distinct numbers in the range [0, n], 
return the only number in the range that is missing from the array.
Input: nums = [3,0,1]
Output: 2

Complexity:
Time:  
Space: 
"""

#code goes here
class Solution:
    def missingNumber(self, nums: list[int]) -> int:

        l = len(nums) 
        return reduce(lambda acc,i: acc+i, range(0,l+1), 0) - reduce(lambda acc,i: acc+i, nums, 0)
        #OR
        '''
        for i in range(0,len(nums)+1):
            if i not in nums:
        '''


""" 
# SOLUTION NOTES

## Approach
- method 1- find length of array and calculate sum of a range till that length from 0
- now subtract it from the sum of the new array - that gives the missing number
- method 2 - (it is slower) loop through the range and check each element, if it is not in nums return it

## Complexity
Time: 
Space:

## What I learned
- reduce works faster than looping through array !
"""