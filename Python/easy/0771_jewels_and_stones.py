"""
Problem: Jewels and Stones
Link: https://leetcode.com/problems/jewels-and-stones/
Difficulty: Easy

Description:
You're given strings jewels representing the types of stones that are jewels, and stones representing the stones you have. Each character in stones is a type of stone you have. You want to know how many of the stones you have are also jewels.

Letters are case sensitive, so "a" is considered a different type of stone from "A".

Complexity:
Time:
Space:
"""

class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        '''
        c=0
        for ch in jewels:
            c=c+stones.count(ch)
        return c
        ''' 
        return (sum([s in set(jewels) for s in stones]))

""" 
# SOLUTION NOTES

## Approach
- second appraoch is beter for large jewels and stones
- becuase it coverts to hashes and compares in O(1) time 

## Why this works


## Complexity


## What I learned

"""