-- Write your PostgreSQL query statement below
with cte as (select *, 
lag(temperature,1) over(order by recorddate) as temp_change,
lag(recorddate,1) over(order by recorddate) as date_change
from weather
)

select id
from cte
where temperature > temp_change and recorddate - date_change = 1