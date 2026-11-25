"""
Problem: Self Dividing Number (LeetCode #728)
Link: https://leetcode.com/problems/self-dividing-numbers/
Difficulty: Easy

Description:
Given an integer num, repeatedly add all its digits until the result has only one digit, and return it.

Complexity:
Time: 
Space: 
"""
class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        out=[]
        for num in range(left, right+1):
            
            temp=num
            s=0
            
            flag=False
            while num>0:
                d=num%10
                if d==0: 
                    flag=True  
                    break 
                elif temp%d!=0:
                    flag=True
                    break
                num=num//10
            if flag==False:
                out.append(temp) 
        return out
                
            
""" 
# SOLUTION NOTES

## Approach
1. go thorugh each number from 1 to 100
2. for each number check if its sum of digits adds up to nummber
3. if yes add to list
3. if digit is 0 or if sum is not equal to number break

## Why this works
because of nested loops and checking 2 conditions

## Complexity


## What I learned
we can write while,else and not use flag variables
"""
        
