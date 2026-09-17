-- 1
CREATE TABLE INSIGHT_1 AS 
SELECT
    FLOOR(SCHEDULED_DEPARTURE / 100) AS departure_hour,
    COUNT(*) AS total_flights,
    SUM(CASE WHEN CANCELLED = 0 THEN 1 ELSE 0 END) AS operated_flights,
    SUM(CASE WHEN CANCELLED = 1 THEN 1 ELSE 0 END) AS cancelled_flights,
    SUM(CASE WHEN CANCELLED = 0 AND ARRIVAL_DELAY > 15 THEN 1 ELSE 0 END) AS delayed_arrival_flights,
    SUM(CASE WHEN CANCELLED = 0 AND DEPARTURE_DELAY > 15 THEN 1 ELSE 0 END) AS delayed_departure_flights,
    ROUND(SUM(CASE WHEN CANCELLED = 0 AND ARRIVAL_DELAY > 15 THEN 1 ELSE 0 END) * 100.0 / NULLIF(SUM(CASE WHEN CANCELLED = 0 THEN 1 ELSE 0 END), 0), 2) AS arrival_delay_rate,
    ROUND(SUM(CASE WHEN CANCELLED = 0 AND DEPARTURE_DELAY > 15 THEN 1 ELSE 0 END) * 100.0 / NULLIF(SUM(CASE WHEN CANCELLED = 0 THEN 1 ELSE 0 END), 0), 2) AS departure_delay_rate,
    ROUND(AVG(CASE WHEN CANCELLED = 0 THEN ARRIVAL_DELAY END), 2) AS avg_arrival_delay,
    ROUND(AVG(CASE WHEN CANCELLED = 0 THEN DEPARTURE_DELAY END), 2) AS avg_departure_delay
FROM flights
WHERE SCHEDULED_DEPARTURE IS NOT NULL
GROUP BY FLOOR(SCHEDULED_DEPARTURE / 100)
ORDER BY departure_hour;

SELECT * FROM INSIGHT_1;
-- --------------------------------------------------------------------------------------------------------
CREATE TABLE INSIGHT_2 AS
SELECT
    MONTH,
    COUNT(*) AS total_flights,
    SUM(CASE WHEN CANCELLED = 0 THEN 1 ELSE 0 END) AS operated_flights,
    SUM(CASE WHEN CANCELLED = 1 THEN 1 ELSE 0 END) AS cancelled_flights,
    SUM(CASE WHEN CANCELLED = 0 AND ARRIVAL_DELAY > 15 THEN 1 ELSE 0 END) AS delayed_arrival_flights,
    SUM(CASE WHEN CANCELLED = 0 AND DEPARTURE_DELAY > 15 THEN 1 ELSE 0 END) AS delayed_departure_flights,
    ROUND(SUM(CASE WHEN CANCELLED = 0 AND ARRIVAL_DELAY > 15 THEN 1 ELSE 0 END) * 100.0 / NULLIF(SUM(CASE WHEN CANCELLED = 0 THEN 1 ELSE 0 END), 0), 2) AS arrival_delay_rate,
    ROUND(SUM(CASE WHEN CANCELLED = 0 AND DEPARTURE_DELAY > 15 THEN 1 ELSE 0 END) * 100.0 / NULLIF(SUM(CASE WHEN CANCELLED = 0 THEN 1 ELSE 0 END), 0), 2) AS departure_delay_rate,
    ROUND(SUM(CASE WHEN CANCELLED = 1 THEN 1 ELSE 0 END) * 100.0 / NULLIF(COUNT(*), 0), 2) AS cancellation_rate,
    ROUND(AVG(CASE WHEN CANCELLED = 0 THEN ARRIVAL_DELAY END), 2) AS avg_arrival_delay,
    ROUND(AVG(CASE WHEN CANCELLED = 0 THEN DEPARTURE_DELAY END), 2) AS avg_departure_delay
FROM flights
GROUP BY MONTH
ORDER BY MONTH;

SELECT * FROM INSIGHT_2 ORDER BY MONTH;

-- 3
CREATE TABLE INSIGHT_3 AS
SELECT
    AIRLINE AS airline_code,
    COUNT(*) AS total_flights,
    SUM(CASE WHEN CANCELLED = 0 THEN 1 ELSE 0 END) AS operated_flights,
    SUM(CASE WHEN CANCELLED = 1 THEN 1 ELSE 0 END) AS cancelled_flights,
    SUM(CASE WHEN CANCELLED = 0 AND ARRIVAL_DELAY > 15 THEN 1 ELSE 0 END) AS delayed_arrival_flights,
    SUM(CASE WHEN CANCELLED = 0 AND DEPARTURE_DELAY > 15 THEN 1 ELSE 0 END) AS delayed_departure_flights,
    ROUND(SUM(CASE WHEN CANCELLED = 0 AND ARRIVAL_DELAY > 15 THEN 1 ELSE 0 END) * 100.0 / NULLIF(SUM(CASE WHEN CANCELLED = 0 THEN 1 ELSE 0 END), 0), 2) AS arrival_delay_rate,
    ROUND(SUM(CASE WHEN CANCELLED = 0 AND DEPARTURE_DELAY > 15 THEN 1 ELSE 0 END) * 100.0 / NULLIF(SUM(CASE WHEN CANCELLED = 0 THEN 1 ELSE 0 END), 0), 2) AS departure_delay_rate,
    ROUND(SUM(CASE WHEN CANCELLED = 1 THEN 1 ELSE 0 END) * 100.0 / NULLIF(COUNT(*), 0), 2) AS cancellation_rate,
    ROUND(AVG(CASE WHEN CANCELLED = 0 THEN ARRIVAL_DELAY END), 2) AS avg_arrival_delay,
    ROUND(AVG(CASE WHEN CANCELLED = 0 THEN DEPARTURE_DELAY END), 2) AS avg_departure_delay
FROM flights
GROUP BY AIRLINE
ORDER BY arrival_delay_rate DESC;

SELECT * FROM INSIGHT_3;
SHOW TABLES LIKE 'INSIGHT_3';

-- 4 
CREATE TABLE INSIGHT_4 AS
SELECT
    airport_code,
    SUM(total_flights) AS total_flights,
    SUM(operated_flights) AS operated_flights,
    SUM(cancelled_flights) AS cancelled_flights,
    SUM(delayed_departures) AS delayed_departures,
    ROUND(SUM(delayed_departures) * 100.0 / NULLIF(SUM(operated_flights), 0), 2) AS departure_delay_rate,
    ROUND(SUM(cancelled_flights) * 100.0 / NULLIF(SUM(total_flights), 0), 2) AS cancellation_rate,
    ROUND(SUM(sum_departure_delay) * 1.0 / NULLIF(SUM(operated_flights), 0), 2) AS avg_departure_delay,
    ROUND(SUM(sum_arrival_delay) * 1.0 / NULLIF(SUM(operated_flights), 0), 2) AS avg_arrival_delay
FROM dashboard_airports
GROUP BY airport_code;

SELECT
    airport_code,
    total_flights,
    operated_flights,
    departure_delay_rate,
    cancellation_rate,
    avg_departure_delay,
    avg_arrival_delay
FROM INSIGHT_4
ORDER BY total_flights DESC
LIMIT 15;

SELECT
    airport_code,
    total_flights,
    operated_flights,
    departure_delay_rate,
    cancellation_rate,
    avg_departure_delay,
    avg_arrival_delay
FROM INSIGHT_4
WHERE operated_flights >= 1000
ORDER BY total_flights
LIMIT 15;

SELECT
    volume_group,
    COUNT(*) AS airports,
    ROUND(AVG(total_flights), 0) AS avg_flights,
    ROUND(AVG(departure_delay_rate), 2) AS avg_departure_delay_rate,
    ROUND(AVG(cancellation_rate), 2) AS avg_cancellation_rate,
    ROUND(AVG(avg_departure_delay), 2) AS avg_departure_delay,
    ROUND(AVG(avg_arrival_delay), 2) AS avg_arrival_delay
FROM
(
    SELECT
        airport_code,
        total_flights,
        departure_delay_rate,
        cancellation_rate,
        avg_departure_delay,
        avg_arrival_delay,
        NTILE(4) OVER (ORDER BY total_flights) AS volume_group
    FROM INSIGHT_4
    WHERE operated_flights >= 1000
) AS airport_groups
GROUP BY volume_group
ORDER BY volume_group;

CREATE TABLE INSIGHT_5 AS
SELECT
    SUM(air_system_delay) AS air_system_delay,
    SUM(security_delay) AS security_delay,
    SUM(airline_delay) AS airline_delay,
    SUM(late_aircraft_delay) AS late_aircraft_delay,
    SUM(weather_delay) AS weather_delay
FROM dashboard_disruptions;

CREATE TABLE INSIGHT_5_CAUSES AS
SELECT 'Air System' AS delay_cause, air_system_delay AS delay_minutes
FROM INSIGHT_5

UNION ALL

SELECT 'Security', security_delay
FROM INSIGHT_5

UNION ALL

SELECT 'Airline', airline_delay
FROM INSIGHT_5

UNION ALL

SELECT 'Late Aircraft', late_aircraft_delay
FROM INSIGHT_5

UNION ALL

SELECT 'Weather', weather_delay
FROM INSIGHT_5;

SELECT
    delay_cause,
    delay_minutes,
    ROUND(
        delay_minutes * 100.0
        / NULLIF(SUM(delay_minutes) OVER (), 0),
        2
    ) AS contribution_pct
FROM INSIGHT_5_CAUSES
ORDER BY delay_minutes DESC;

CREATE TABLE INSIGHT_6 AS
SELECT
    SUM(carrier_cancellations) AS carrier_cancellations,
    SUM(weather_cancellations) AS weather_cancellations,
    SUM(air_system_cancellations) AS air_system_cancellations,
    SUM(security_cancellations) AS security_cancellations,
    SUM(unknown_cancellations) AS unknown_cancellations
FROM dashboard_disruptions;

CREATE TABLE INSIGHT_6_CAUSES AS
SELECT 'Airline / Carrier' AS cancellation_reason, carrier_cancellations AS cancelled_flights
FROM INSIGHT_6

UNION ALL

SELECT 'Weather', weather_cancellations
FROM INSIGHT_6

UNION ALL

SELECT 'Air System', air_system_cancellations
FROM INSIGHT_6

UNION ALL

SELECT 'Security', security_cancellations
FROM INSIGHT_6

UNION ALL

SELECT 'Unknown', unknown_cancellations
FROM INSIGHT_6;

SELECT
    cancellation_reason,
    cancelled_flights,
    ROUND(
        cancelled_flights * 100.0
        / NULLIF(SUM(cancelled_flights) OVER (), 0),
        2
    ) AS contribution_pct
FROM INSIGHT_6_CAUSES
ORDER BY cancelled_flights DESC;

-- 8 
CREATE TABLE INSIGHT_7 AS
SELECT
    DAY_OF_WEEK AS day_of_week,
    COUNT(*) AS total_flights,
    SUM(CASE WHEN CANCELLED = 0 THEN 1 ELSE 0 END) AS operated_flights,
    SUM(CASE WHEN CANCELLED = 1 THEN 1 ELSE 0 END) AS cancelled_flights,
    SUM(CASE WHEN CANCELLED = 0 AND ARRIVAL_DELAY > 15 THEN 1 ELSE 0 END) AS delayed_arrival_flights,
    SUM(CASE WHEN CANCELLED = 0 AND DEPARTURE_DELAY > 15 THEN 1 ELSE 0 END) AS delayed_departure_flights,
    ROUND(SUM(CASE WHEN CANCELLED = 0 AND ARRIVAL_DELAY > 15 THEN 1 ELSE 0 END) * 100.0 / NULLIF(SUM(CASE WHEN CANCELLED = 0 THEN 1 ELSE 0 END), 0), 2) AS arrival_delay_rate,
    ROUND(SUM(CASE WHEN CANCELLED = 0 AND DEPARTURE_DELAY > 15 THEN 1 ELSE 0 END) * 100.0 / NULLIF(SUM(CASE WHEN CANCELLED = 0 THEN 1 ELSE 0 END), 0), 2) AS departure_delay_rate,
    ROUND(SUM(CASE WHEN CANCELLED = 1 THEN 1 ELSE 0 END) * 100.0 / NULLIF(COUNT(*), 0), 2) AS cancellation_rate,
    ROUND(AVG(CASE WHEN CANCELLED = 0 THEN ARRIVAL_DELAY END), 2) AS avg_arrival_delay,
    ROUND(AVG(CASE WHEN CANCELLED = 0 THEN DEPARTURE_DELAY END), 2) AS avg_departure_delay
FROM flights
WHERE DAY_OF_WEEK IS NOT NULL
GROUP BY DAY_OF_WEEK
ORDER BY DAY_OF_WEEK;

SELECT * FROM INSIGHT_7;

-- 8 
CREATE TABLE INSIGHT_8 AS
SELECT
    MONTH AS month,
    SUM(weather_delay) AS weather_delay_minutes,
    SUM(weather_cancellations) AS weather_cancellations,
    SUM(total_flights) AS total_flights,
    ROUND(
        SUM(weather_cancellations) * 100.0
        / NULLIF(SUM(total_flights), 0),
        2
    ) AS weather_cancellation_rate
FROM dashboard_disruptions
GROUP BY MONTH
ORDER BY MONTH;

SELECT * FROM INSIGHT_8;

-- 9 
CREATE TABLE INSIGHT_9 AS
SELECT
    AIRLINE AS airline_code,
    SUM(CASE WHEN CANCELLED = 0 AND DEPARTURE_DELAY > 15 THEN 1 ELSE 0 END) AS delayed_departure_flights,
    SUM(CASE WHEN CANCELLED = 0 AND DEPARTURE_DELAY > 15 AND ARRIVAL_DELAY < DEPARTURE_DELAY THEN 1 ELSE 0 END) AS recovered_flights,
    ROUND(
        SUM(CASE WHEN CANCELLED = 0 AND DEPARTURE_DELAY > 15 AND ARRIVAL_DELAY < DEPARTURE_DELAY THEN 1 ELSE 0 END) * 100.0
        / NULLIF(SUM(CASE WHEN CANCELLED = 0 AND DEPARTURE_DELAY > 15 THEN 1 ELSE 0 END), 0),
        2
    ) AS recovery_rate,
    ROUND(AVG(CASE WHEN CANCELLED = 0 AND DEPARTURE_DELAY > 15 THEN DEPARTURE_DELAY END), 2) AS avg_departure_delay,
    ROUND(AVG(CASE WHEN CANCELLED = 0 AND DEPARTURE_DELAY > 15 THEN ARRIVAL_DELAY END), 2) AS avg_arrival_delay,
    ROUND(AVG(CASE WHEN CANCELLED = 0 AND DEPARTURE_DELAY > 15 THEN DEPARTURE_DELAY - ARRIVAL_DELAY END), 2) AS avg_minutes_recovered
FROM flights
GROUP BY AIRLINE
ORDER BY recovery_rate DESC;

SELECT * FROM INSIGHT_9;

-- 10

CREATE TABLE INSIGHT_10 AS
SELECT
    ORIGIN_AIRPORT AS origin_airport,
    DESTINATION_AIRPORT AS destination_airport,
    COUNT(*) AS total_flights,
    SUM(CASE WHEN CANCELLED = 0 THEN 1 ELSE 0 END) AS operated_flights,
    SUM(CASE WHEN CANCELLED = 1 THEN 1 ELSE 0 END) AS cancelled_flights,
    SUM(CASE WHEN CANCELLED = 0 AND ARRIVAL_DELAY > 15 THEN 1 ELSE 0 END) AS delayed_arrival_flights,
    SUM(CASE WHEN CANCELLED = 0 AND DEPARTURE_DELAY > 15 THEN 1 ELSE 0 END) AS delayed_departure_flights,
    ROUND(SUM(CASE WHEN CANCELLED = 0 AND ARRIVAL_DELAY > 15 THEN 1 ELSE 0 END) * 100.0 / NULLIF(SUM(CASE WHEN CANCELLED = 0 THEN 1 ELSE 0 END), 0), 2) AS arrival_delay_rate,
    ROUND(SUM(CASE WHEN CANCELLED = 0 AND DEPARTURE_DELAY > 15 THEN 1 ELSE 0 END) * 100.0 / NULLIF(SUM(CASE WHEN CANCELLED = 0 THEN 1 ELSE 0 END), 0), 2) AS departure_delay_rate,
    ROUND(SUM(CASE WHEN CANCELLED = 1 THEN 1 ELSE 0 END) * 100.0 / NULLIF(COUNT(*), 0), 2) AS cancellation_rate,
    ROUND(AVG(CASE WHEN CANCELLED = 0 THEN ARRIVAL_DELAY END), 2) AS avg_arrival_delay,
    ROUND(AVG(CASE WHEN CANCELLED = 0 THEN DEPARTURE_DELAY END), 2) AS avg_departure_delay
FROM flights
WHERE ORIGIN_AIRPORT IS NOT NULL
  AND DESTINATION_AIRPORT IS NOT NULL
GROUP BY ORIGIN_AIRPORT, DESTINATION_AIRPORT
ORDER BY total_flights DESC;

SELECT * FROM INSIGHT_10;