"""
Problem: Reverse Words in a String 3
Link: https://leetcode.com/problems/reverse-words-in-a-string-iii/
Difficulty: Easy
Approach: spliy and then w[::-1]


Description:
Given a string s, reverse the order of characters in each word within a sentence while still preserving whitespace and initial word order.

Example 1:

Input: s = "Let's take LeetCode contest"
Output: "s'teL ekat edoCteeL tsetnoc"

Complexity:
Time:  
Space: O(1)
"""

#code goes here

class Solution:
    def reverseWords(self, s: str) -> str:
        out=''
        for w in s.split():
            #out=out+''.join(list(reversed(w)))+' '
            out=out+''.join(w[::-1])+' '

        return out.strip()
        


""" 
# SOLUTION NOTES

## Approach
- split words by space and join the reversed words


## Complexity
Time: 
Space: 

## What I learned

"""