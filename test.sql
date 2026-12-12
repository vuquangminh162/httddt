TRUNCATE TABLE sensor_readings;
INSERT INTO sensor_readings (
        device_id,
        weight_g,
        volume_ml,
        battery,
        recorded_at
    )
VALUES (
        'DRAIN_02',
        350.5,
        120.0,
        95,
        '2026-12-13 08:00:00'
    );
INSERT INTO sensor_readings (
        device_id,
        weight_g,
        volume_ml,
        battery,
        recorded_at
    )
VALUES (
        'DRAIN_02',
        390.5,
        160.0,
        94,
        '2026-12-13 09:00:00'
    );
INSERT INTO sensor_readings (
        device_id,
        weight_g,
        volume_ml,
        battery,
        recorded_at
    )
VALUES (
        'DRAIN_01',
        280.5,
        100.0,
        98,
        '2026-12-13 10:00:00'
    );
SELECT *
FROM sensor_readings;
SELECT *
FROM sensor_readings
WHERE device_id = 'DRAIN_02';
SELECT *
FROM sensor_readings
ORDER BY recorded_at DESC;
SELECT *
FROM sensor_readings
WHERE device_id = 'DRAIN_02'
ORDER BY recorded_at DESC
LIMIT 5;
SELECT SUM(volume_ml)
FROM sensor_readings;
SELECT *
FROM sensor_readings
ORDER BY id DESC
LIMIT 5;