-- Problem: 181 Employees Earning More Than Their Managers
-- https://leetcode.com/problems/employees-earning-more-than-their-managers/
/* Write your PL/SQL query statement below */
SELECT e.name as Employee
FROM Employee e, Employee m
WHERE e.managerId = m.id
AND e.salary > m.salary;

/*
used self join as both employee and manager are in same table
*/
