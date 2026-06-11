
SELECT COUNT(*) FROM visits;
-- 1
SELECT * FROM visits
WHERE status = 'Completed';

-- 2
SELECT * FROM visits
WHERE amount_paid > 30000;

-- 3
SELECT * FROM visitors
WHERE age BETWEEN 20 AND 40;

-- 4
SELECT * FROM attractions
WHERE type = 'Mountain';

-- 5
SELECT * FROM cable_cars
WHERE capacity_per_hour > 500;-- 6
SELECT status, COUNT(*)
FROM visits
GROUP BY status
HAVING COUNT(*) > 50;

-- 7
SELECT visitor_id, SUM(amount_paid)
FROM visits
GROUP BY visitor_id
HAVING SUM(amount_paid) > 50000;

-- 8
SELECT attraction_id, COUNT(*) as visits_count
FROM visits
GROUP BY attraction_id
HAVING COUNT(*) > 10;

-- 9
SELECT cable_id, AVG(amount_paid)
FROM visits
GROUP BY cable_id
HAVING AVG(amount_paid) > 20000;

-- 10
SELECT visit_date, SUM(amount_paid)
FROM visits
GROUP BY visit_date
HAVING SUM(amount_paid) > 10000;

-- 11
SELECT v.visit_id, vi.full_name, v.amount_paid
FROM visits v
JOIN visitors vi ON v.visitor_id = vi.visitor_id;

-- 12
SELECT v.visit_id, a.attraction_name
FROM visits v
JOIN attractions a ON v.attraction_id = a.attraction_id;

-- 13
SELECT v.visit_id, c.cable_name
FROM visits v
JOIN cable_cars c ON v.cable_id = c.cable_id;

-- 14
SELECT vi.full_name, v.amount_paid
FROM visitors vi
JOIN visits v ON vi.visitor_id = v.visitor_id;

-- 15
SELECT a.attraction_name, r.resort_name
FROM attractions a
JOIN resorts r ON a.resort_id = r.resort_id;

-- 16
SELECT c.cable_name, r.resort_name
FROM cable_cars c
JOIN resorts r ON c.resort_id = r.resort_id;

-- 17
SELECT v.visit_id, vi.country
FROM visits v
JOIN visitors vi ON v.visitor_id = vi.visitor_id;

-- 18
SELECT a.attraction_name, v.tickets_count
FROM visits v
JOIN attractions a ON v.attraction_id = a.attraction_id;

-- 19
SELECT vi.full_name, c.cable_name
FROM visits v
JOIN visitors vi ON v.visitor_id = vi.visitor_id
JOIN cable_cars c ON v.cable_id = c.cable_id;

-- 20
SELECT r.resort_name, a.attraction_name
FROM resorts r
JOIN attractions a ON r.resort_id = a.resort_id;

-- 21
SELECT *,
RANK() OVER (ORDER BY amount_paid DESC)
FROM visits;

-- 22
SELECT *,
SUM(amount_paid) OVER (PARTITION BY visitor_id)
FROM visits;

-- 23
SELECT *,
AVG(amount_paid) OVER ()
FROM visits;

-- 24
SELECT *,
ROW_NUMBER() OVER (PARTITION BY status ORDER BY amount_paid DESC)
FROM visits;

-- 25
SELECT *,
MAX(amount_paid) OVER (PARTITION BY visitor_id)
FROM visits;

-- 26
SELECT *
FROM visits
WHERE amount_paid > (SELECT AVG(amount_paid) FROM visits);

-- 27
SELECT *
FROM visitors
WHERE visitor_id IN (SELECT visitor_id FROM visits);

-- 28
SELECT attraction_id, COUNT(*)
FROM visits
GROUP BY attraction_id
HAVING COUNT(*) > 5;

-- 29
WITH avg_pay AS (
    SELECT AVG(amount_paid) as avg_amount FROM visits
)
SELECT *
FROM visits, avg_pay
WHERE visits.amount_paid > avg_pay.avg_amount;

-- 30
WITH visitor_total AS (
    SELECT visitor_id, SUM(amount_paid) as total
    FROM visits
    GROUP BY visitor_id
)
SELECT *
FROM visitor_total
WHERE total > 50000;