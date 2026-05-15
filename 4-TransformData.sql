drop table if exists cleaned_orders;

create table cleaned_orders as (
	select distinct 
		order_id,
		customer_id, 
		order_date,
		product_name,
		amount,
		TO_CHAR(order_date,'YYY-MM') as order_month
	from ORDERS
	where status = 'completed' and AMOUNT > 0
);

drop table if exists customer_summary;

create table customer_summary as
select 
	c.customer_id,
	CONCAT(c.first_name, ' ', c.last_name) as full_name,
	c.country,
	COUNT(co.order_id) as total_completed_orders,
	COALESCE(SUM(co.amount),0) as total_revenue,
	MIN(co.order_date) as first_order_date,
	MAX(co.order_date) as last_order_date,
	case
			when exists(
				select 1 
				from subscriptions s 
				where s.customer_id = c.customer_id
				and s.status = 'active'
			)
			then true
			else false
	end as is_active_subscriber
from customers c
left join cleaned_orders co 
	on c.customer_id = co.customer_id
	
group by c.customer_id, c.first_name, c.last_name, c.country;


-- metrics

select 
	order_month,
	SUM(amount) as total_revenue,
	COUNT(distinct customer_id) as unique_customers,
	AVG(amount) as average_order_value
	
from cleaned_orders
group by order_month
order by order_month;


	