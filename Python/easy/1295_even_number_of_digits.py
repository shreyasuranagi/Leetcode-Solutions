"""
Problem: Even Number of Digits
Link: https://leetcode.com/problems/find-numbers-with-even-number-of-digits/
Difficulty: Easy
Approach: if condition with len()


Description:
Given an array nums of integers, return how many of them contain an even number of digits.

Complexity:
Time:  
Space: 
"""

#code goes here

class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        count=0
        for n in nums:
            if len(str(n))%2==0:
                count+=1
        return count 


""" 
# SOLUTION NOTES

## Approach
- instead of going through the number, converting to string and finding its length works

## Why this works
- 


"""