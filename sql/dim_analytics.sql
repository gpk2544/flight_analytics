USE flight_analytics;

DROP TABLE IF EXISTS dashboard_overview;

CREATE TABLE dashboard_overview AS

SELECT
    AIRLINE AS airline_code,
    MONTH AS month,

    /* =========================================
       FLIGHT VOLUME & OUTCOMES
       ========================================= */

    COUNT(*) AS total_flights,

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN 1
            ELSE 0
        END
    ) AS operated_flights,

    SUM(
        CASE
            WHEN CANCELLED = 1
            THEN 1
            ELSE 0
        END
    ) AS cancelled_flights,

    SUM(
        CASE
            WHEN CANCELLED = 0
             AND ARRIVAL_DELAY <= 15
            THEN 1
            ELSE 0
        END
    ) AS on_time_flights,

    SUM(
        CASE
            WHEN CANCELLED = 0
             AND ARRIVAL_DELAY > 15
            THEN 1
            ELSE 0
        END
    ) AS delayed_flights,

    SUM(
        CASE
            WHEN CANCELLED = 0
             AND DEPARTURE_DELAY > 15
            THEN 1
            ELSE 0
        END
    ) AS departure_delayed_flights,

    SUM(
        CASE
            WHEN DIVERTED = 1
            THEN 1
            ELSE 0
        END
    ) AS diverted_flights,


    /* =========================================
       TOTAL DELAY MINUTES
       ========================================= */

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN COALESCE(ARRIVAL_DELAY, 0)
            ELSE 0
        END
    ) AS sum_arrival_delay,

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN COALESCE(DEPARTURE_DELAY, 0)
            ELSE 0
        END
    ) AS sum_departure_delay,

    SUM(
        CASE
            WHEN CANCELLED = 0
             AND DEPARTURE_DELAY IS NOT NULL
             AND ARRIVAL_DELAY IS NOT NULL
            THEN DEPARTURE_DELAY - ARRIVAL_DELAY
            ELSE 0
        END
    ) AS sum_delay_recovery,


    /* =========================================
       AVERAGE DELAYS
       ========================================= */

    AVG(
        CASE
            WHEN CANCELLED = 0
            THEN ARRIVAL_DELAY
        END
    ) AS avg_arrival_delay,

    AVG(
        CASE
            WHEN CANCELLED = 0
            THEN DEPARTURE_DELAY
        END
    ) AS avg_departure_delay,


    /* =========================================
       DELAY CAUSES
       ========================================= */

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN COALESCE(AIR_SYSTEM_DELAY, 0)
            ELSE 0
        END
    ) AS air_system_delay,

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN COALESCE(SECURITY_DELAY, 0)
            ELSE 0
        END
    ) AS security_delay,

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN COALESCE(AIRLINE_DELAY, 0)
            ELSE 0
        END
    ) AS airline_delay,

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN COALESCE(LATE_AIRCRAFT_DELAY, 0)
            ELSE 0
        END
    ) AS late_aircraft_delay,

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN COALESCE(WEATHER_DELAY, 0)
            ELSE 0
        END
    ) AS weather_delay,


    /* =========================================
       CANCELLATION REASONS
       ========================================= */

    SUM(
        CASE
            WHEN CANCELLED = 1
             AND CANCELLATION_REASON = 'A'
            THEN 1
            ELSE 0
        END
    ) AS carrier_cancellations,

    SUM(
        CASE
            WHEN CANCELLED = 1
             AND CANCELLATION_REASON = 'B'
            THEN 1
            ELSE 0
        END
    ) AS weather_cancellations,

    SUM(
        CASE
            WHEN CANCELLED = 1
             AND CANCELLATION_REASON = 'C'
            THEN 1
            ELSE 0
        END
    ) AS air_system_cancellations,

    SUM(
        CASE
            WHEN CANCELLED = 1
             AND CANCELLATION_REASON = 'D'
            THEN 1
            ELSE 0
        END
    ) AS security_cancellations,

    SUM(
        CASE
            WHEN CANCELLED = 1
             AND (
                 CANCELLATION_REASON IS NULL
                 OR CANCELLATION_REASON NOT IN ('A', 'B', 'C', 'D')
             )
            THEN 1
            ELSE 0
        END
    ) AS unknown_cancellations

FROM flights

GROUP BY
    AIRLINE,
    MONTH

ORDER BY
    AIRLINE,
    MONTH;
    
CREATE INDEX idx_dashboard_overview_airline ON dashboard_overview (airline_code);

CREATE INDEX idx_dashboard_overview_month ON dashboard_overview (month);

CREATE INDEX idx_dashboard_overview_airline_month ON dashboard_overview (airline_code, month);

CREATE INDEX idx_dashboard_overview_month_airline ON dashboard_overview (month, airline_code);

SELECT COUNT(*) AS row_count
FROM dashboard_overview;
SELECT
    MIN(month) AS first_month,
    MAX(month) AS last_month,
    COUNT(DISTINCT airline_code) AS airlines,
    COUNT(DISTINCT month) AS months
FROM dashboard_overview;
SELECT
    SUM(total_flights) AS total_flights,
    SUM(operated_flights) AS operated_flights,
    SUM(cancelled_flights) AS cancelled_flights
FROM dashboard_overview;

-- -------------------------------------------------------------------------------------------------------------------------------------
USE flight_analytics;

DROP TABLE IF EXISTS dashboard_airlines;

CREATE TABLE dashboard_airlines AS

SELECT
    AIRLINE AS airline_code,
    MONTH AS month,

    /* =========================================
       FLIGHT VOLUME & OUTCOMES
       ========================================= */

    COUNT(*) AS total_flights,

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN 1
            ELSE 0
        END
    ) AS operated_flights,

    SUM(
        CASE
            WHEN CANCELLED = 1
            THEN 1
            ELSE 0
        END
    ) AS cancelled_flights,

    SUM(
        CASE
            WHEN CANCELLED = 0
             AND ARRIVAL_DELAY <= 15
            THEN 1
            ELSE 0
        END
    ) AS on_time_flights,

    SUM(
        CASE
            WHEN CANCELLED = 0
             AND ARRIVAL_DELAY > 15
            THEN 1
            ELSE 0
        END
    ) AS delayed_flights,

    SUM(
        CASE
            WHEN CANCELLED = 0
             AND DEPARTURE_DELAY > 15
            THEN 1
            ELSE 0
        END
    ) AS departure_delayed_flights,

    SUM(
        CASE
            WHEN DIVERTED = 1
            THEN 1
            ELSE 0
        END
    ) AS diverted_flights,


    /* =========================================
       DELAY MINUTES
       ========================================= */

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN COALESCE(ARRIVAL_DELAY, 0)
            ELSE 0
        END
    ) AS sum_arrival_delay,

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN COALESCE(DEPARTURE_DELAY, 0)
            ELSE 0
        END
    ) AS sum_departure_delay,

    SUM(
        CASE
            WHEN CANCELLED = 0
             AND DEPARTURE_DELAY IS NOT NULL
             AND ARRIVAL_DELAY IS NOT NULL
            THEN DEPARTURE_DELAY - ARRIVAL_DELAY
            ELSE 0
        END
    ) AS sum_delay_recovery,


    /* =========================================
       AVERAGE DELAYS
       ========================================= */

    AVG(
        CASE
            WHEN CANCELLED = 0
            THEN ARRIVAL_DELAY
        END
    ) AS avg_arrival_delay,

    AVG(
        CASE
            WHEN CANCELLED = 0
            THEN DEPARTURE_DELAY
        END
    ) AS avg_departure_delay,


    /* =========================================
       DELAY CAUSES
       ========================================= */

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN COALESCE(AIR_SYSTEM_DELAY, 0)
            ELSE 0
        END
    ) AS air_system_delay,

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN COALESCE(SECURITY_DELAY, 0)
            ELSE 0
        END
    ) AS security_delay,

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN COALESCE(AIRLINE_DELAY, 0)
            ELSE 0
        END
    ) AS airline_delay,

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN COALESCE(LATE_AIRCRAFT_DELAY, 0)
            ELSE 0
        END
    ) AS late_aircraft_delay,

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN COALESCE(WEATHER_DELAY, 0)
            ELSE 0
        END
    ) AS weather_delay,


    /* =========================================
       CANCELLATION REASONS
       ========================================= */

    SUM(
        CASE
            WHEN CANCELLED = 1
             AND CANCELLATION_REASON = 'A'
            THEN 1
            ELSE 0
        END
    ) AS carrier_cancellations,

    SUM(
        CASE
            WHEN CANCELLED = 1
             AND CANCELLATION_REASON = 'B'
            THEN 1
            ELSE 0
        END
    ) AS weather_cancellations,

    SUM(
        CASE
            WHEN CANCELLED = 1
             AND CANCELLATION_REASON = 'C'
            THEN 1
            ELSE 0
        END
    ) AS air_system_cancellations,

    SUM(
        CASE
            WHEN CANCELLED = 1
             AND CANCELLATION_REASON = 'D'
            THEN 1
            ELSE 0
        END
    ) AS security_cancellations,

    SUM(
        CASE
            WHEN CANCELLED = 1
             AND (
                 CANCELLATION_REASON IS NULL
                 OR CANCELLATION_REASON NOT IN ('A', 'B', 'C', 'D')
             )
            THEN 1
            ELSE 0
        END
    ) AS unknown_cancellations

FROM flights

GROUP BY
    AIRLINE,
    MONTH

ORDER BY
    AIRLINE,
    MONTH;
    
CREATE INDEX idx_dashboard_airlines_airline
ON dashboard_airlines (airline_code);

CREATE INDEX idx_dashboard_airlines_month
ON dashboard_airlines (month);

CREATE INDEX idx_dashboard_airlines_airline_month
ON dashboard_airlines (airline_code, month);

CREATE INDEX idx_dashboard_airlines_month_airline
ON dashboard_airlines (month, airline_code);


SELECT COUNT(*) AS row_count
FROM dashboard_airlines;

SELECT
    SUM(total_flights) AS total_flights,
    SUM(operated_flights) AS operated_flights,
    SUM(cancelled_flights) AS cancelled_flights
FROM dashboard_airlines;


-- --------------------------------------------------------------------------------------------------------------------------------
USE flight_analytics;

DROP TABLE IF EXISTS dashboard_airports;

CREATE TABLE dashboard_airports AS

SELECT
    f.ORIGIN_AIRPORT AS airport_code,
    f.MONTH AS month,

    /* =========================================
       FLIGHT VOLUME & OUTCOMES
       ========================================= */

    COUNT(*) AS total_flights,

    SUM(
        CASE
            WHEN f.CANCELLED = 0
            THEN 1
            ELSE 0
        END
    ) AS operated_flights,

    SUM(
        CASE
            WHEN f.CANCELLED = 1
            THEN 1
            ELSE 0
        END
    ) AS cancelled_flights,

    SUM(
        CASE
            WHEN f.CANCELLED = 0
             AND f.DEPARTURE_DELAY <= 15
            THEN 1
            ELSE 0
        END
    ) AS on_time_departures,

    SUM(
        CASE
            WHEN f.CANCELLED = 0
             AND f.DEPARTURE_DELAY > 15
            THEN 1
            ELSE 0
        END
    ) AS delayed_departures,

    SUM(
        CASE
            WHEN f.DIVERTED = 1
            THEN 1
            ELSE 0
        END
    ) AS diverted_flights,


    /* =========================================
       DEPARTURE DELAY MINUTES
       ========================================= */

    SUM(
        CASE
            WHEN f.CANCELLED = 0
            THEN COALESCE(f.DEPARTURE_DELAY, 0)
            ELSE 0
        END
    ) AS sum_departure_delay,


    /* =========================================
       ARRIVAL DELAY
       ========================================= */

    SUM(
        CASE
            WHEN f.CANCELLED = 0
            THEN COALESCE(f.ARRIVAL_DELAY, 0)
            ELSE 0
        END
    ) AS sum_arrival_delay,


    /* =========================================
       AVERAGE DELAYS
       ========================================= */

    AVG(
        CASE
            WHEN f.CANCELLED = 0
            THEN f.DEPARTURE_DELAY
        END
    ) AS avg_departure_delay,

    AVG(
        CASE
            WHEN f.CANCELLED = 0
            THEN f.ARRIVAL_DELAY
        END
    ) AS avg_arrival_delay,


    /* =========================================
       DELAY RECOVERY
       ========================================= */

    SUM(
        CASE
            WHEN f.CANCELLED = 0
             AND f.DEPARTURE_DELAY IS NOT NULL
             AND f.ARRIVAL_DELAY IS NOT NULL
            THEN f.DEPARTURE_DELAY - f.ARRIVAL_DELAY
            ELSE 0
        END
    ) AS sum_delay_recovery,


    /* =========================================
       DELAY CAUSES
       ========================================= */

    SUM(
        CASE
            WHEN f.CANCELLED = 0
            THEN COALESCE(f.AIR_SYSTEM_DELAY, 0)
            ELSE 0
        END
    ) AS air_system_delay,

    SUM(
        CASE
            WHEN f.CANCELLED = 0
            THEN COALESCE(f.SECURITY_DELAY, 0)
            ELSE 0
        END
    ) AS security_delay,

    SUM(
        CASE
            WHEN f.CANCELLED = 0
            THEN COALESCE(f.AIRLINE_DELAY, 0)
            ELSE 0
        END
    ) AS airline_delay,

    SUM(
        CASE
            WHEN f.CANCELLED = 0
            THEN COALESCE(f.LATE_AIRCRAFT_DELAY, 0)
            ELSE 0
        END
    ) AS late_aircraft_delay,

    SUM(
        CASE
            WHEN f.CANCELLED = 0
            THEN COALESCE(f.WEATHER_DELAY, 0)
            ELSE 0
        END
    ) AS weather_delay,


    /* =========================================
       CANCELLATION REASONS
       ========================================= */

    SUM(
        CASE
            WHEN f.CANCELLED = 1
             AND f.CANCELLATION_REASON = 'A'
            THEN 1
            ELSE 0
        END
    ) AS carrier_cancellations,

    SUM(
        CASE
            WHEN f.CANCELLED = 1
             AND f.CANCELLATION_REASON = 'B'
            THEN 1
            ELSE 0
        END
    ) AS weather_cancellations,

    SUM(
        CASE
            WHEN f.CANCELLED = 1
             AND f.CANCELLATION_REASON = 'C'
            THEN 1
            ELSE 0
        END
    ) AS air_system_cancellations,

    SUM(
        CASE
            WHEN f.CANCELLED = 1
             AND f.CANCELLATION_REASON = 'D'
            THEN 1
            ELSE 0
        END
    ) AS security_cancellations

FROM flights f

GROUP BY
    f.ORIGIN_AIRPORT,
    f.MONTH

ORDER BY
    f.ORIGIN_AIRPORT,
    f.MONTH;
    
CREATE INDEX idx_dashboard_airports_airport
ON dashboard_airports (airport_code);

CREATE INDEX idx_dashboard_airports_month
ON dashboard_airports (month);

CREATE INDEX idx_dashboard_airports_airport_month
ON dashboard_airports (airport_code, month);

CREATE INDEX idx_dashboard_airports_month_airport
ON dashboard_airports (month, airport_code);

SELECT
    MIN(month) AS first_month,
    MAX(month) AS last_month,
    COUNT(DISTINCT airport_code) AS airports,
    COUNT(DISTINCT month) AS months
FROM dashboard_airports;

SELECT
    SUM(total_flights) AS total_flights,
    SUM(operated_flights) AS operated_flights,
    SUM(cancelled_flights) AS cancelled_flights
FROM dashboard_airports;

-- -----------------------------------------------------------------------------------------------------------------------------
USE flight_analytics;

DROP TABLE IF EXISTS dashboard_disruptions;

CREATE TABLE dashboard_disruptions AS

SELECT
    AIRLINE AS airline_code,
    MONTH AS month,

    /* =========================================
       FLIGHT VOLUME
       ========================================= */

    COUNT(*) AS total_flights,

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN 1
            ELSE 0
        END
    ) AS operated_flights,

    SUM(
        CASE
            WHEN CANCELLED = 1
            THEN 1
            ELSE 0
        END
    ) AS cancelled_flights,

    SUM(
        CASE
            WHEN DIVERTED = 1
            THEN 1
            ELSE 0
        END
    ) AS diverted_flights,


    /* =========================================
       DELAYED FLIGHTS
       ========================================= */

    SUM(
        CASE
            WHEN CANCELLED = 0
             AND ARRIVAL_DELAY > 15
            THEN 1
            ELSE 0
        END
    ) AS delayed_flights,

    SUM(
        CASE
            WHEN CANCELLED = 0
             AND DEPARTURE_DELAY > 15
            THEN 1
            ELSE 0
        END
    ) AS departure_delayed_flights,


    /* =========================================
       TOTAL DELAY MINUTES
       ========================================= */

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN COALESCE(ARRIVAL_DELAY, 0)
            ELSE 0
        END
    ) AS sum_arrival_delay,

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN COALESCE(DEPARTURE_DELAY, 0)
            ELSE 0
        END
    ) AS sum_departure_delay,


    /* =========================================
       DELAY CAUSES
       ========================================= */

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN COALESCE(AIR_SYSTEM_DELAY, 0)
            ELSE 0
        END
    ) AS air_system_delay,

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN COALESCE(SECURITY_DELAY, 0)
            ELSE 0
        END
    ) AS security_delay,

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN COALESCE(AIRLINE_DELAY, 0)
            ELSE 0
        END
    ) AS airline_delay,

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN COALESCE(LATE_AIRCRAFT_DELAY, 0)
            ELSE 0
        END
    ) AS late_aircraft_delay,

    SUM(
        CASE
            WHEN CANCELLED = 0
            THEN COALESCE(WEATHER_DELAY, 0)
            ELSE 0
        END
    ) AS weather_delay,


    /* =========================================
       CANCELLATION REASONS
       ========================================= */

    SUM(
        CASE
            WHEN CANCELLED = 1
             AND CANCELLATION_REASON = 'A'
            THEN 1
            ELSE 0
        END
    ) AS carrier_cancellations,

    SUM(
        CASE
            WHEN CANCELLED = 1
             AND CANCELLATION_REASON = 'B'
            THEN 1
            ELSE 0
        END
    ) AS weather_cancellations,

    SUM(
        CASE
            WHEN CANCELLED = 1
             AND CANCELLATION_REASON = 'C'
            THEN 1
            ELSE 0
        END
    ) AS air_system_cancellations,

    SUM(
        CASE
            WHEN CANCELLED = 1
             AND CANCELLATION_REASON = 'D'
            THEN 1
            ELSE 0
        END
    ) AS security_cancellations,

    SUM(
        CASE
            WHEN CANCELLED = 1
             AND (
                 CANCELLATION_REASON IS NULL
                 OR CANCELLATION_REASON NOT IN ('A', 'B', 'C', 'D')
             )
            THEN 1
            ELSE 0
        END
    ) AS unknown_cancellations

FROM flights

GROUP BY
    AIRLINE,
    MONTH

ORDER BY
    AIRLINE,
    MONTH;

CREATE INDEX idx_dashboard_disruptions_airline
ON dashboard_disruptions (airline_code);

CREATE INDEX idx_dashboard_disruptions_month
ON dashboard_disruptions (month);

CREATE INDEX idx_dashboard_disruptions_airline_month
ON dashboard_disruptions (airline_code, month);

CREATE INDEX idx_dashboard_disruptions_month_airline
ON dashboard_disruptions (month, airline_code);

SELECT COUNT(*) AS row_count
FROM dashboard_disruptions;

SELECT
    SUM(total_flights) AS total_flights,
    SUM(operated_flights) AS operated_flights,
    SUM(cancelled_flights) AS cancelled_flights
FROM dashboard_disruptions;