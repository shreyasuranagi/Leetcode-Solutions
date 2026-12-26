"""
Problem: Keyboard Row
Link: https://leetcode.com/problems/keyboard-row/
Difficulty: Easy
Approach: 

Description:Given an array of strings words, return the words that can be typed using letters of the alphabet on only one row of American keyboard like the image below.

Input: words = ["Hello","Alaska","Dad","Peace"]

Output: ["Alaska","Dad"]

Explanation:

Both "a" and "A" are in the 2nd row of the American keyboard due to case insensitivity.

Complexity:
Time:  
Space: 
"""

#code goes here
class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        out=[]
        for w in words:
            s1=set(w.lower())
            if s1-set('qwertyuiop')==set() or s1-set('asdfghjkl')==set() or s1-set('zxcvbnm')==set():
                out.append(w)
        return out
        




""" 
# SOLUTION NOTES

## Approach
- use set difference to find out if all characters fo a word are subet of the lettrs in a row or not

## Why this works
- better than using two loops to check letter by letter
- more efficient

## Complexity
Time: 
Space: 

## What I learned
- 
"""