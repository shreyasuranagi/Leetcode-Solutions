

-- Problem: 1068 Product Sales Analysis 1
-- https://leetcode.com/problems/product-sales-analysis-i/description/

/* Write your PL/SQL query statement below */


/* Write your PL/SQL query statement below */
select p.product_name, s.year, s.price
from Sales s left outer join Product p
on s.product_id=p.product_id;

/*
giving alias makes it run faster! - good practice
*/