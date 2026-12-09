"""
Problem: 1304. Find N Unique Integers Sum up to Zero
Link: https://leetcode.com/problems/find-n-unique-integers-sum-up-to-zero/
Difficulty: Easy
Approach: for loop


Description:
Given an integer n, return any array containing n unique integers such that they add up to 0.

Example 1:

Input: n = 5
Output: [-7,-1,1,3,4]
Explanation: These arrays also are accepted [-5,-1,1,2,3] , [-3,-1,2,-2,4].

Complexity:
Time:  
Space: 
"""

#code goes here

class Solution:
    def sumZero(self, n: int) -> list[int]:
        target=0
        out=[]
        temp=n
        for i in range(0,n//2):

            out.append(temp)
            out.append(-temp)
            temp-=1
        if n%2==1:
            out.append(0)

        return out


""" 
# SOLUTION NOTES

## Approach
            # if no. is even
            # first take any random number
            # add that and its complement
            # repeat

            # if no. is odd, repeat n-1 times, just add 0

## Why this works
- 

"""