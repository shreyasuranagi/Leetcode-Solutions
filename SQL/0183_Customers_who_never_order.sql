-- Problem: 183 customers-who-never-order
-- https://leetcode.com/problems/customers-who-never-order/

/* Write your PL/SQL query statement below */
SELECT c.name AS Customers
FROM Customers c, Orders o
WHERE c.id=o.id(+);
/*
approach:
join the tables and get unmatched records of Customers table -> Left join
*/