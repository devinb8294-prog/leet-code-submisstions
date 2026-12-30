# Write your MySQL query statement below
select name, bonus
from employee e
left join bonus b on e.empid = b.empid 
where b.empid is NULL or bonus < 1000