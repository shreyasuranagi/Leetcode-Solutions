

-- Problem: 0620 Not Boring Movies
-- https://leetcode.com/problems/not-boring-movies/

/* Write your PL/SQL query statement below */
select *
from Cinema
where description not like 'boring' and MOD(id,2)=1
order by rating desc;

/*
simple where clasue and filter conditions
*/