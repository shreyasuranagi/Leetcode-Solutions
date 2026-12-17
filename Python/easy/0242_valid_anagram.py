
"""
Problem: Valid Anagram
Link: https://leetcode.com/problems/valid-anagram/
Difficulty: Easy
Approach: replace() ->sorted() -> dictionary

Description:
Given two strings s and t, return true if t is an anagram of s, and false otherwise.

Example 1:
Input: s = "anagram", t = "nagaram"
Output: true


Complexity:
Time:  
Space: 
"""

#code goes here

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        '''
        if len(s)!=len(t):
            return False
        for ch in s:
            if ch in t:
                t=t.replace(ch,'',1)
        if t=='':
            return True
        else:
            return False
        '''


        #return sorted(s)==sorted(t)

        d={}
        if len(s)!=len(t):
            return False
        for ch in s:
            d[ch] = d.get(ch,0)+1

        for ch in t:
            if ch in d:
                if d[ch]!=0:
                    d[ch]-=1
                else:
                    return False
            else:
                return False
        return True



""" 
# SOLUTION NOTES

## Approach
- replace()
- sorted()
- dictionary()

## Why this works
- 

## Complexity
Time: 
Space: 

## What I learned
- dictonary method faster than > sorted() faster than > replace()

"""