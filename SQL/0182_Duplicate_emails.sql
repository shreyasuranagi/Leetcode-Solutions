-- Problem: 182 Duplicate emails
-- https://leetcode.com/problems/duplicate-emails/

/* Write your PL/SQL query statement below */
SELECT email as Email
FROM Person
GROUP BY email
HAVING COUNT(*) > 1

/*
group by email then count those having more than 1 as count
*/
