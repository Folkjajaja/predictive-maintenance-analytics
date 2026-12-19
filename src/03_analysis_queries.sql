SELECT 
    COUNT(*) AS total_records,
    SUM(machine_failure) AS total_failures,
    ROUND(SUM(machine_failure) * 100.0 / COUNT(*), 2) AS failure_rate_pct
FROM machine_logs;


SELECT 
    type,
    COUNT(*) AS total_records,
    SUM(machine_failure) AS total_failures,
    ROUND(SUM(machine_failure) * 100.0 / COUNT(*), 2) AS failure_rate_pct
FROM machine_logs
GROUP BY type
ORDER BY failure_rate_pct DESC;

SELECT 
    SUM(twf) AS tool_wear_failure,
    SUM(hdf) AS heat_dissipation_failure,
    SUM(pwf) AS power_failure,
    SUM(osf) AS overstrain_failure,
    SUM(rnf) AS random_failure
FROM machine_logs;


SELECT 
    machine_failure,
    ROUND(AVG(air_temp_k), 2) AS avg_air_temp,
    ROUND(AVG(process_temp_k), 2) AS avg_process_temp,
    ROUND(AVG(rotational_speed_rpm), 2) AS avg_rpm,
    ROUND(AVG(torque_nm), 2) AS avg_torque,
    ROUND(AVG(tool_wear_min), 2) AS avg_tool_wear
FROM machine_logs
GROUP BY machine_failure;