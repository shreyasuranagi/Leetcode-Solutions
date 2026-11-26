"""
Problem: 58. Length of Last Word
Link: https://leetcode.com/problems/length-of-last-word/description/
Difficulty: Easy

Description:
# Given a string s consisting of words and spaces, return the length of the last word in the string.

# A word is a maximal substring consisting of non-space characters only.

Complexity:
Time: 
Space:

"""
class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        '''
        #using method split
        a=s.trim().split()
        return len(a[-1])
        '''

        #without split method
        i=len(s)-1
        if s[i]==' ':
            while s[i]==' ':
                 i=i-1
                
               
            
        c=0
        while s[i]!=' ' and i>=0:
            c=c+1
            i=i-1
        return c

""" 
# SOLUTION NOTES

## Approach
1. without using methdos first check if last character is empty then loop till it fins a non-space char
2. now loop throght again decrementing index variable each time till a space is encoutered.
3. keep a count while looping
4. return the count


## Complexity


## What I learned
- we can write in both methods and without emthods
- edge case-ending with trailing spaces
"""