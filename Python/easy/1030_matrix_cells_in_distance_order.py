"""
Problem: Matrix cells in distance order
Link: https://leetcode.com/problems/matrix-cells-in-distance-order/
Difficulty: Easy
Approach: nested loops and dictionary


Description:
You are given four integers row, cols, rCenter, and cCenter. There is a rows x cols matrix and you are on the cell with the coordinates (rCenter, cCenter).

Return the coordinates of all cells in the matrix, sorted by their distance from (rCenter, cCenter) from the smallest distance to the largest distance. You may return the answer in any order that satisfies this condition.

The distance between two cells (r1, c1) and (r2, c2) is |r1 - r2| + |c1 - c2|.

 

Example 1:

Input: rows = 1, cols = 2, rCenter = 0, cCenter = 0
Output: [[0,0],[0,1]]
Explanation: The distances from (0, 0) to other cells are: [0,1]

Complexity:
Time:  
Space: 
"""

#code goes here

class Solution:
    def allCellsDistOrder(self, rows: int, cols: int, rCenter: int, cCenter: int) -> list[list[int]]:
        d={}
        out=[]
        for i in range(0,rows):
            for j in range(0,cols):
                dist=abs(rCenter-i)+abs(cCenter-j)
                if dist not in d:
                    d[dist]=[]
                d[dist].append([i,j])
        for k in sorted(d):
            for item in d[k]:
                out.append(item)

        return out
                


""" 
# SOLUTION NOTES

## Approach
- go through nested loops for the matrix
- use formula at each iteration
- add cell to dictionary key and value as the cell
- go through the sorted dictionary

## Why this works
- 


"""