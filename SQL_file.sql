create database traffic_accident;
use traffic_accident;
select * from project_dataset;

###mean
SELECT AVG(lane_count) AS mean1 FROM project_dataset;
SELECT AVG(speed_limit_kmph) AS mean2 FROM project_dataset;
SELECT AVG(blackspot_score) AS mean3 FROM project_dataset;
SELECT AVG(latitude) AS mean4 FROM project_dataset;
SELECT AVG(longitude) AS mean5 FROM project_dataset;
SELECT AVG(day_of_week) AS mean6 FROM project_dataset;
SELECT AVG(hour_of_day) AS mean7 FROM project_dataset;
SELECT AVG(vehicle_count_per_hr) AS mean8 FROM project_dataset;
SELECT AVG(avg_speed_kmph) AS mean9 FROM project_dataset;
SELECT AVG(green_duration_s) AS mean10 FROM project_dataset;
SELECT AVG(red_duration_s) AS mean11 FROM project_dataset;
SELECT AVG(cycle_time_s) AS mean12 FROM project_dataset;
SELECT AVG(yellow_duration_s) AS mean13 FROM project_dataset;
SELECT AVG(violations_count) AS mean14 FROM project_dataset;
SELECT AVG(vehicles_involved) AS mean15 FROM project_dataset;
SELECT AVG(veh_count_at_accident) AS mean16 FROM project_dataset;

-- Median (approximate using OFFSET)
SELECT speed_limit_kmph AS median_value
FROM project_dataset
ORDER BY speed_limit_kmph
LIMIT 1 OFFSET (SELECT FLOOR(COUNT(*) / 2) FROM project_dataset);

SELECT blackspot_score AS median_value
FROM project_dataset
ORDER BY blackspot_score
LIMIT 1 OFFSET (SELECT FLOOR(COUNT(*) / 2) FROM project_dataset);

SELECT latitude AS median_value
FROM project_dataset
ORDER BY latitude
LIMIT 1 OFFSET (SELECT FLOOR(COUNT(*) / 2) FROM project_dataset);

SELECT longitude AS median_value
FROM project_dataset
ORDER BY longitude
LIMIT 1 OFFSET (SELECT FLOOR(COUNT(*) / 2) FROM project_dataset);

SELECT day_of_week AS median_value
FROM project_dataset
ORDER BY 
LIMIT 1 OFFSET (SELECT FLOOR(COUNT(*) / 2) FROM project_dataset);

SELECT hour_of_day AS median_value
FROM project_dataset
ORDER BY hour_of_day
LIMIT 1 OFFSET (SELECT FLOOR(COUNT(*) / 2) FROM project_dataset);

SELECT vehicle_count_per_hr AS median_value
FROM project_dataset
ORDER BY vehicle_count_per_hr
LIMIT 1 OFFSET (SELECT FLOOR(COUNT(*) / 2) FROM project_dataset);

SELECT avg_speed_kmph AS median_value
FROM project_dataset
ORDER BY avg_speed_kmph
LIMIT 1 OFFSET (SELECT FLOOR(COUNT(*) / 2) FROM project_dataset);

SELECT green_duration_s AS median_value
FROM project_dataset
ORDER BY green_duration_s
LIMIT 1 OFFSET (SELECT FLOOR(COUNT(*) / 2) FROM project_dataset);

SELECT red_duration_s AS median_value
FROM project_dataset
ORDER BY red_duration_s
LIMIT 1 OFFSET (SELECT FLOOR(COUNT(*) / 2) FROM project_dataset);

SELECT cycle_time_s AS median_value
FROM project_dataset
ORDER BY cycle_time_s
LIMIT 1 OFFSET (SELECT FLOOR(COUNT(*) / 2) FROM project_dataset);

SELECT yellow_duration_s AS median_value
FROM project_dataset
ORDER BY yellow_duration_s
LIMIT 1 OFFSET (SELECT FLOOR(COUNT(*) / 2) FROM project_dataset);

SELECT violations_count AS median_value
FROM project_dataset
ORDER BY violations_count
LIMIT 1 OFFSET (SELECT FLOOR(COUNT(*) / 2) FROM project_dataset);

SELECT vehicles_involved AS median_value
FROM project_dataset
ORDER BY vehicles_involved
LIMIT 1 OFFSET (SELECT FLOOR(COUNT(*) / 2) FROM project_dataset);

SELECT veh_count_at_accident AS median_value
FROM project_dataset
ORDER BY veh_count_at_accident
LIMIT 1 OFFSET (SELECT FLOOR(COUNT(*) / 2) FROM project_dataset);



-- Mode
SELECT lane_count, COUNT(*) AS frequency
FROM project_dataset
GROUP BY lane_count
ORDER BY frequency DESC
LIMIT 1;

SELECT speed_limit_kmph, COUNT(*) AS frequency
FROM project_dataset
GROUP BY speed_limit_kmph
ORDER BY frequency DESC
LIMIT 1;

SELECT blackspot_score, COUNT(*) AS frequency
FROM project_dataset
GROUP BY blackspot_score
ORDER BY frequency DESC
LIMIT 1;

SELECT latitude, COUNT(*) AS frequency
FROM project_dataset
GROUP BY latitude
ORDER BY frequency DESC
LIMIT 1;

SELECT longitude, COUNT(*) AS frequency
FROM project_dataset
GROUP BY longitude
ORDER BY frequency DESC
LIMIT 1;

SELECT day_of_week, COUNT(*) AS frequency
FROM project_dataset
GROUP BY day_of_week
ORDER BY frequency DESC
LIMIT 1;

SELECT hour_of_day, COUNT(*) AS frequency
FROM project_dataset
GROUP BY hour_of_day
ORDER BY frequency DESC
LIMIT 1;

SELECT vehicle_count_per_hr, COUNT(*) AS frequency
FROM project_dataset
GROUP BY vehicle_count_per_hr
ORDER BY frequency DESC
LIMIT 1;

SELECT avg_speed_kmph, COUNT(*) AS frequency
FROM project_dataset
GROUP BY avg_speed_kmph
ORDER BY frequency DESC
LIMIT 1;

SELECT green_duration_s, COUNT(*) AS frequency
FROM project_dataset
GROUP BY green_duration_s 
ORDER BY frequency DESC
LIMIT 1;

SELECT red_duration_s, COUNT(*) AS frequency
FROM project_dataset
GROUP BY red_duration_s
ORDER BY frequency DESC
LIMIT 1;

SELECT cycle_time_s, COUNT(*) AS frequency
FROM project_dataset
GROUP BY cycle_time_s
ORDER BY frequency DESC
LIMIT 1;

SELECT yellow_duration_s, COUNT(*) AS frequency
FROM project_dataset
GROUP BY yellow_duration_s
ORDER BY frequency DESC
LIMIT 1;

SELECT violations_count, COUNT(*) AS frequency
FROM project_dataset
GROUP BY violations_count
ORDER BY frequency DESC
LIMIT 1;

SELECT , COUNT(*) AS frequency
FROM project_dataset
GROUP BY 
ORDER BY frequency DESC
LIMIT 1;

SELECT vehicles_involved, COUNT(*) AS frequency
FROM project_dataset
GROUP BY vehicles_involved
ORDER BY frequency DESC
LIMIT 1;

SELECT veh_count_at_accident, COUNT(*) AS frequency
FROM project_dataset
GROUP BY veh_count_at_accident
ORDER BY frequency DESC
LIMIT 1;

-- Variance and Standard Deviation
SELECT 
  VARIANCE(lane_count) AS variance_value,
  STDDEV(lane_count) AS stddev_value
FROM project_dataset;

SELECT 
  VARIANCE(speed_limit_kmph

) AS variance_value,
  STDDEV(speed_limit_kmph

) AS stddev_value
FROM project_dataset;

SELECT 
  VARIANCE(blackspot_score) AS variance_value,
  STDDEV(blackspot_score) AS stddev_value
FROM project_dataset;

SELECT 
  VARIANCE(latitude) AS variance_value,
  STDDEV(latitude) AS stddev_value
FROM project_dataset;

SELECT 
  VARIANCE(longitude) AS variance_value,
  STDDEV(longitude) AS stddev_value
FROM project_dataset;

SELECT 
  VARIANCE(day_of_week) AS variance_value,
  STDDEV(day_of_week) AS stddev_value
FROM project_dataset;

SELECT 
  VARIANCE(hour_of_day) AS variance_value,
  STDDEV(hour_of_day) AS stddev_value
FROM project_dataset;

SELECT 
  VARIANCE(vehicle_count_per_hr) AS variance_value,
  STDDEV(vehicle_count_per_hr) AS stddev_value
FROM project_dataset;

SELECT 
  VARIANCE(avg_speed_kmph) AS variance_value,
  STDDEV(avg_speed_kmph) AS stddev_value
FROM project_dataset;

SELECT 
  VARIANCE(green_duration_s) AS variance_value,
  STDDEV(green_duration_s) AS stddev_value
FROM project_dataset;

SELECT 
  VARIANCE(red_duration_s) AS variance_value,
  STDDEV(red_duration_s) AS stddev_value
FROM project_dataset;

SELECT 
  VARIANCE(cycle_time_s) AS variance_value,
  STDDEV(cycle_time_s) AS stddev_value
FROM project_dataset;

SELECT 
  VARIANCE(yellow_duration_s

) AS variance_value,
  STDDEV(yellow_duration_s

) AS stddev_value
FROM project_dataset;

SELECT 
  VARIANCE(violations_count) AS variance_value,
  STDDEV(violations_count) AS stddev_value
FROM project_dataset;

SELECT 
  VARIANCE(vehicles_involved) AS variance_value,
  STDDEV(vehicles_involved) AS stddev_value
FROM project_dataset;

SELECT 
  VARIANCE(veh_count_at_accident) AS variance_value,
  STDDEV(veh_count_at_accident) AS stddev_value
FROM project_dataset;

SELECT 
  VARIANCE() AS variance_value,
  STDDEV() AS stddev_value
FROM project_dataset;


-- Range (max - min)
SELECT 
  MAX(lane_count) - MIN(lane_count) AS range_value
FROM project_dataset;

SELECT 
  MAX(speed_limit_kmph) - MIN(speed_limit_kmph) AS range_value
FROM project_dataset;

SELECT 
  MAX(blackspot_score) - MIN(blackspot_score) AS range_value
FROM project_dataset;

SELECT 
  MAX(latitude) - MIN(latitude) AS range_value
FROM project_dataset;


SELECT 
  MAX(longitude) - MIN(longitude) AS range_value
FROM project_dataset;

SELECT 
  MAX(day_of_week) - MIN(day_of_week) AS range_value
FROM project_dataset;

SELECT 
  MAX(hour_of_day) - MIN(hour_of_day) AS range_value
FROM project_dataset;

SELECT 
  MAX(vehicle_count_per_hr) - MIN(vehicle_count_per_hr) AS range_value
FROM project_dataset;

SELECT 
  MAX(avg_speed_kmph) - MIN(avg_speed_kmph) AS range_value
FROM project_dataset;

SELECT 
  MAX(green_duration_s) - MIN(green_duration_s) AS range_value
FROM project_dataset;

SELECT 
  MAX(red_duration_s) - MIN(red_duration_s) AS range_value
FROM project_dataset;

SELECT 
  MAX(cycle_time_s) - MIN(cycle_time_s) AS range_value
FROM project_dataset;

SELECT 
  MAX(yellow_duration_s) - MIN(yellow_duration_s) AS range_value
FROM project_dataset;

SELECT 
  MAX(violations_count) - MIN(violations_count) AS range_value
FROM project_dataset;

SELECT 
  MAX(vehicles_involved) - MIN(vehicles_involved) AS range_value
FROM project_dataset;

SELECT 
  MAX(veh_count_at_accident) - MIN(veh_count_at_accident) AS range_value
FROM project_dataset;

-- Skewness
-- Kurtosis
select 
(
sum(power(lane_count -(select avg(lane_count) from project_dataset),3))/
(count(*) * power((select stddev(lane_count) from project_dataset),3))
)as skewness from project_dataset;

select (
sum(power(lane_count-(select mean(lane_count) from project_dataset),4))
/(count(*) * power((select stddev(lane_count) from project_dataset),4))-3)as kurtosis from project_dataset;





select 
(
sum(power(speed_limit_kmph -(select avg(speed_limit_kmph) from project_dataset),3))/
(count(*) * power((select stddev(speed_limit_kmph) from project_dataset),3))
)as skewness from project_dataset;

select (
sum(power(speed_limit_kmph-(select mean(speed_limit_kmph) from project_dataset),4))
/(count(*) * power((select stddev(speed_limit_kmph) from project_dataset),4))-3)as kurtosis from project_dataset;



select 
(
sum(power(blackspot_score -(select avg(blackspot_score) from project_dataset),3))/
(count(*) * power((select stddev(blackspot_score) from coal),3))
)as skewness from project_dataset;

select (
sum(power(blackspot_score-(select mean(blackspot_score) from project_dataset),4))
/(count(*) * power((select stddev(blackspot_score) from coal),4))-3)as kurtosis from project_dataset;


select 
(
sum(power(latitude -(select avg(latitude) from project_dataset),3))/
(count(*) * power((select stddev(latitude) from project_dataset),3))
)as skewness from project_dataset;

select (
sum(power(longitude-(select mean(longitude) from project_dataset),4))
/(count(*) * power((select stddev(longitude) from project_dataset),4))-3)as kurtosis from project_dataset;


select 
(
sum(power(day_of_week -(select avg(day_of_week) from project_dataset),3))/
(count(*) * power((select stddev(day_of_week) from project_dataset),3))
)as skewness from projectr_dataset;

select (
sum(power(hour_of_day-(select mean(hour_of_day) from project_dataset),4))
/(count(*) * power((select stddev(hour_of_day) from project_dataset),4))-3)as kurtosis from project_dataset;


select 
(
sum(power(vehicle_count_per_hr -(select avg() from project_dataset),3))/
(count(*) * power((select stddev(vehicle_count_per_hr) from project_dataset),3))
)as skewness from project_dataset;

select (
sum(power(vehicle_count_per_hr-(select mean() from project_dataset),4))
/(count(*) * power((select stddev(vehicle_count_per_hr) from project_dataset),4))-3)as kurtosis from project_dataset;


select 
(
sum(power( avg_speed_kmph-(select avg(avg_speed_kmph) from project_dataset),3))/
(count(*) * power((select stddev(avg_speed_kmph) from project_dataset),3))
)as skewness from project_dataset;

select (
sum(power(avg_speed_kmph-(select mean(avg_speed_kmph) from project_dataset),4))
/(count(*) * power((select stddev(avg_speed_kmph) from project_dataset),4))-3)as kurtosis from project_dataset;

select 
(
sum(power(green_duration_s -(select avg(green_duration_s) from project_dataset),3))/
(count(*) * power((select stddev(green_duration_s) from project_dataset),3))
)as skewness from project_dataset;

select (
sum(power(green_duration_s-(select mean(green_duration_s) from project_dataset),4))
/(count(*) * power((select stddev(green_duration_s) from coal),4))-3)as kurtosis from project_dataset;


select 
(
sum(power(red_duration_s -(select avg(red_duration_s) from project_dataset),3))/
(count(*) * power((select stddev(red_duration_s) from project_dataset),3))
)as skewness from project_dataset;

select (
sum(power(red_duration_s-(select mean(red_duration_s) from project_dataset),4))
/(count(*) * power((select stddev(red_duration_s) from project_dataset),4))-3)as kurtosis from project_dataset;


select 
(
sum(power(cycle_time_s -(select avg(cycle_time_s) from project_dataset),3))/
(count(*) * power((select stddev(cycle_time_s) from project_dataset),3))
)as skewness from project_dataset;

select (
sum(power(cycle_time_s-(select mean(cycle_time_s) from project_dataset),4))
/(count(*) * power((select stddev(cycle_time_s) from project_dataset),4))-3)as kurtosis from project_dataset;


select 
(
sum(power(yellow_duration_s -(select avg(yellow_duration_s) from project_dataset),3))/
(count(*) * power((select stddev(yellow_duration_s) from project_dataset),3))
)as skewness from project_dataset;

select (
sum(power(yellow_duration_s-(select mean(yellow_duration_s) from project_dataset),4))
/(count(*) * power((select stddev(yellow_duration_s) from project_dataset),4))-3)as kurtosis from project_dataset;


select 
(
sum(power(violations_count -(select avg(violations_count) from project_dataset),3))/
(count(*) * power((select stddev(violations_count) from project_dataset),3))
)as skewness from project_dataset;

select (
sum(power(violations_count-(select mean(violations_count) from project_dataset),4))
/(count(*) * power((select stddev(violations_count) from project_dataset),4))-3)as kurtosis from project_dataset;


select 
(
sum(power( vehicles_involved-(select avg(vehicles_involved) from project_dataset),3))/
(count(*) * power((select stddev(vehicles_involved) from project_dataset),3))
)as skewness from project_dataset;

select (
sum(power(vehicles_involved-(select mean(vehicles_involved) from project_dataset),4))
/(count(*) * power((select stddev(vehicles_involved) from project_dataset),4))-3)as kurtosis from project_dataset;


select 
(
sum(power(veh_count_at_accident-(select avg(veh_count_at_accident) from project_dataset),3))/
(count(*) * power((select stddev(veh_count_at_accident) from project_dataset),3))
)as skewness from project_dataset;

select (
sum(power(veh_count_at_accident-(select mean(veh_count_at_accident) from project_dataset),4))
/(count(*) * power((select stddev(veh_count_at_accident) from project_dataset),4))-3)as kurtosis from project_dataset;



















