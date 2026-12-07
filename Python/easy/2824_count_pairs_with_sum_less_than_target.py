"""
Problem: Count Pairs Whose Sum is Less than Target
Link: https://leetcode.com/problems/count-pairs-whose-sum-is-less-than-target/
Difficulty: Easy
Approach: Nested Loops

Description: Given a 0-indexed integer array nums of length n and an integer target, 
return the number of pairs (i, j) where 0 <= i < j < n and nums[i] + nums[j] < target.

Complexity:
Time:  
Space: 
"""

class Solution:
    def countPairs(self, nums: List[int], target: int) -> int:
        count=0
        for i in range(1,len(nums)):
            for j in range(0,i):
                if nums[i] + nums[j] < target:
                    count+=1
        return count


""" 
# SOLUTION NOTES

## Approach
- use nested loops to enforce 0<i<j<len(nums)
- keep incrementing count when sum is less than target

## Complexity
Time: 
Space:

## What I learned
- 
"""