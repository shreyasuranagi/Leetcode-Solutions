-- Problem: 175. Combine Two Tables
-- https://leetcode.com/problems/combine-two-tables/description/

/* Write your PL/SQL query statement below */
SELECT firstName, lastName, city, state
FROM Person, Address
WHERE Person.personId = Address.personId(+) ;

/*
used left join so people wiihtout city on rihgt table can still appear in result table
*/
