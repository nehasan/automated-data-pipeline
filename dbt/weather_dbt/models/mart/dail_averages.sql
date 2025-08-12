{{ config(
    materialized='table',
)}}

WITH source AS (
    SELECT *
    FROM {{ ref('weather') }}
)

SELECT
    city,
    DATE(created_at) AS date,
    ROUND(AVG(temp_c)::NUMERIC, 2) AS avg_temp_c,
    ROUND(AVG(temp_f)::NUMERIC, 2) AS avg_temp_f,
    ROUND(AVG(wind_mph)::NUMERIC, 2) AS avg_wind_mph,
    ROUND(AVG(wind_kph)::NUMERIC, 2) AS avg_wind_kph,
    ROUND(AVG(pressure_in)::NUMERIC, 2) AS avg_pressure_in,
    ROUND(AVG(humidity)::NUMERIC, 2) AS avg_humidity
FROM
    source
GROUP BY
    city,
    DATE(created_at)
ORDER BY
    city,
    DATE(created_at) DESC
    
    
    
    