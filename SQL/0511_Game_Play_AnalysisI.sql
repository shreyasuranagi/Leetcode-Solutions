

-- Problem: 0511 Game Play Analysis I
-- https://leetcode.com/problems/game-play-analysis-i/submissions/2214888540/

/* Write your PL/SQL query statement below */


SELECT player_id as "player_id", TO_CHAR(MIN(event_date),'yyyy-mm-dd') as "first_login"
FROM Activity
GROUP BY player_id;

/*
group by email then count those having more than 1 as count
*/