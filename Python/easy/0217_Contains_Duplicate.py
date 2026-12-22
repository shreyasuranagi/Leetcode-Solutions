"""
Problem: Contains Duplicate
Link: https://leetcode.com/problems/contains-duplicate/
Difficulty: Easy
Approach: remove() method

Description:

Code
Code Sample
Code Sample
Testcase
Testcase
Test Result
217. Contains Duplicate
Solved
Easy
Topics
premium lock icon
Companies
Given an integer array nums, return true if any value appears at 
least twice in the array, and return false if every element is distinct.

Complexity:
Time: 
Space: 
"""

#code goes here

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        '''
        n = sorted(nums)
        for i in range(len(n)-1):
            if n[i]==n[i+1]:
                return True
        return False 
        '''

        s=set(nums)
        if len(s)!=len(nums):
            return True
        else:
            return False


""" 
# SOLUTION NOTES

## Approach
- if i in nums approach exceeded time limit

## Why this works
- approach one checks two elements at once
- approach 2 is faster, but using memory

## Complexity
Time: 
Space: 

## What I learned
- 
"""