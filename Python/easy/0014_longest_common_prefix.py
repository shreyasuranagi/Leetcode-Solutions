# Problem: Two Sum (LeetCode #1)
# Link: https://leetcode.com/problems/longest-common-prefix/
# Difficulty: Easy
#
# Description:
# Write a function to find the longest common prefix string amongst an array of strings.

# If there is no common prefix, return an empty string "".


class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        out=''
        commonl=[]
        maxprefix=''
        s1=strs[0]
        #flag=0

       
        for i in range(len(s1)): #0->5 0
            flag=0 #0
            for j in range(i,len(s1)+1): #0->6 0 
                prefix=''.join(s1[i:j]) #[0:0] -> ''

                if prefix!='':
                    #print(prefix) 
                    for s2 in strs[1:]:
                        if prefix not in s2:
                            flag=1
                            break
                        if len(prefix)>len(maxprefix):
                            maxprefix=prefix
                            #print('max:',maxprefix)
                        commonl.append(prefix)
                        #print(commonl)

                        
                    if flag==1:
                        break

        return maxprefix


""" 
# SOLUTION NOTES

## Approach


## Why this works


## Complexity


## What I learned

"""