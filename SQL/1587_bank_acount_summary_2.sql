

-- Problem: 1587 Bank Account Summary 2
-- https://leetcode.com/problems/bank-account-summary-ii/

/*
Write a solution to report the name and balance of users with a balance higher than 10000. The balance of an account is equal to the sum of the amounts of all transactions involving that account.

Return the result table in any order.
Table: Users

+--------------+---------+
| Column Name  | Type    |
+--------------+---------+
| account      | int     |
| name         | varchar |
+--------------+---------+
account is the primary key (column with unique values) for this table.
Each row of this table contains the account number of each user in the bank.
There will be no two users having the same name in the table.
 

Table: Transactions

+---------------+---------+
| Column Name   | Type    |
+---------------+---------+
| trans_id      | int     |
| account       | int     |
| amount        | int     |
| transacted_on | date    |
+---------------+---------+
*/

/* Write your PL/SQL query statement below */

select u.name, SUM(t.amount) as balance
from Transactions t join Users u
on t.account = u.account
group by t.account, u.name
having SUM(t.amount)>10000;


/* we want all the employees but the condition is only on the bonus */

