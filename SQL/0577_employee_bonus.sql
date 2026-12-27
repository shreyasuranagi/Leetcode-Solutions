

-- Problem: 0577 Employee Bonus
-- https://leetcode.com/problems/employee-bonus/

/*
Write a solution to report the name and bonus amount of each employee who satisfies either of the following:

The employee has a bonus less than 1000.
The employee did not get any bonus.
Return the result table in any order.
*/

/* Write your PL/SQL query statement below */

select name, bonus
from bonus right join employee
on employee.empId=bonus.empId
where bonus<1000 or bonus is null;

/* we want all the employees but the condition is only on the bonus */

