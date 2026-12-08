"""
Problem: Reverse String
Link: https://leetcode.com/problems/reverse-string/
Difficulty: Easy
Approach: Swapping and two pointers


Description:
Write a function that reverses a string. The input string is given as an array of characters s.

You must do this by modifying the input array in-place with O(1) extra memory.

Input: s = ["h","e","l","l","o"]
Output: ["o","l","l","e","h"]

Complexity:
Time:  
Space: O(1)
"""

#code goes here

class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        i=0
        j=len(s)-1
        for x in range(len(s)//2):
            s[i],s[j]=s[j],s[i]
            i=i+1
            j=j-1


""" 
# SOLUTION NOTES

## Approach
- take two pointers i and j at beginning and end of list
- now run  a loop till halfway of list as well swap the number till here
- increment i and decrement j
- swap in place 

## Why this works


## Complexity
Time: 
Space: 

## What I learned
- swapping is an option to chane in memory
"""