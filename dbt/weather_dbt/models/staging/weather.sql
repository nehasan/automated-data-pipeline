{{ config(
    materialized='table',
    unique_key='id'
) }}

WITH source AS(
    SELECT *
    FROM {{ source('dev', 'raw_weather_data') }}
)

SELECT
    id,
    lat,
    lon,
    city,
    region,
    country,
    time_zone,
    temp_c,
    (temp_c * 1.8 + 32) AS temp_f,
    wind_mph,
    (wind_mph / 1000) AS wind_kph,
    wind_dir,
    pressure_in,
    humidity,
    created_at,
    updated_at

FROM source