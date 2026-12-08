"""
Problem: FizzBuzz
Link: https://leetcode.com/problems/fizz-buzz/
Difficulty: Easy
Approach: if-elif


Description:
Given an integer n, return a string array answer (1-indexed) where:

answer[i] == "FizzBuzz" if i is divisible by 3 and 5.
answer[i] == "Fizz" if i is divisible by 3.
answer[i] == "Buzz" if i is divisible by 5.
answer[i] == i (as a string) if none of the above conditions are true.

Complexity:
Time:  
Space: O(1)
"""

#code goes here

class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        out=[]
        for i in range(1,n+1):
            if i%3==0 and i%5==0:
                out.append('FizzBuzz')
            elif i%3==0:
                out.append('Fizz')
            elif i%5==0:
                out.append('Buzz')
            else:
                out.append(str(i))


""" 
# SOLUTION NOTES

## Approach
- first check the common condition 3 and 5, then check 3, then 5 then output str(i)

## Why this works
- check the most general condition then the most specific condition

## Complexity
Time: 
Space: 

## What I learned

"""