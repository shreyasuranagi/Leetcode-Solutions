"""
Problem: Happy Number
Link: https://leetcode.com/problems/happy-number/
Difficulty: Easy
Approach: 

Description:
A happy number is a number defined by the following process:

Starting with any positive integer, replace the number by the sum of the squares of its digits.
Repeat the process until the number equals 1 (where it will stay), or it loops endlessly in a cycle which does not include 1.
Those numbers for which this process ends in 1 are happy.
Return true if n is a happy number, and false if not.

Complexity:
"""

#code goes here
class Solution:
    def isHappy(self, n: int) -> bool:
        while n>=10:
            temp=n
            s=0
            while temp>0:
                d=temp%10
                s=s+d**2
                temp=temp//10
            n=s
        if n==1:
            return True
        else:
            return False


""" 
# SOLUTION NOTES

## Approach
- normal process of extracting digit
- each digit is squared
- but this process happens until we get single digit answer i,ewhile n>=10

## Why this works


## Complexity



"""