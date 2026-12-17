"""
Problem: First unique character in a string
Link: https://leetcode.com/problems/first-unique-character-in-a-string/
Difficulty: Easy
Approach: Not in operator -> find() function

Description:
Given a string s, find the first non-repeating character in it and return its index. 
If it does not exist, return -1.

 

Example 1:
Input: s = "leetcode"
Output: 0
Explanation:
The character 'l' at index 0 is the first character that does not occur at any other index.

Complexity:
Time:  
Space: 
"""

#code goes here

class Solution:
    def firstUniqChar(self, s: str) -> int:
        '''
        for i in range(0,len(s)):
            if s[i] not in s[0:i]+s[i+1:] :
                return i
        return -1
        '''
        for i,ch in enumerate(s):
            if s.find(ch)==s.rfind(ch):
                return i
        return -1





""" 
# SOLUTION NOTES

## Approach
- inital approach:checking remaining characters for the given letter
- optimized: using find() and rfind() function

## Why this works
- find() is an optimized way to search the character

## Complexity
Time: 
Space: 

## What I learned
- string functions provide a faster optimized way than manual coding

"""