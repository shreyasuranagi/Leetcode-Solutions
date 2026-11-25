"""
Problem: Add Digits (LeetCode #258)
Link: https://leetcode.com/problems/add-digits/
Difficulty: Easy

Description:
Given an integer num, repeatedly add all its digits until the result has only one digit, and return it.

Complexity:
Time: 
Space: 
"""

class Solution:
    def addDigits(self, num: int) -> int:
        if num<10:
            return num
        s=0
        while num>0:
            d=num%10
            s=s+d
            num=num//10
        return self.addDigits(s)

""" 
# SOLUTION NOTES

## Approach
1. find sunm of digits
2. if that sum is not less than 10, recursively repeat for that sum
3. stop when sum is less than 10(single digit)

## Why this works
the problem is made of similar subproblems so recursion is best fit

## Complexity


## What I learned

"""
