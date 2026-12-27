-- Healthcare platform: main queries
-- Run them in MySQL after: USE healthcare;

-- 1. Nearest 5 hospitals to a user location
-- In the second POINT, put the user's longitude first, then latitude.
-- The test values below are Kottayam town.
SELECT name, district, ST_Distance_Sphere(
        POINT(longitude, latitude), POINT(76.5222, 9.5916)
    ) / 1000 AS km
FROM hospitals
ORDER BY km
LIMIT 5;

-- 2. Hospitals that offer a speciality, in a district
SELECT h.name, h.district
FROM
    hospitals h
    JOIN hospital_specialities hs ON h.hospital_id = hs.hospital_id
    JOIN specialities s ON hs.speciality_id = s.speciality_id
WHERE
    s.name = 'Cardiology'
    AND h.district = 'Kottayam';

-- 3. Nearest hospitals that offer a speciality
SELECT h.name, h.district, ST_Distance_Sphere(
        POINT(h.longitude, h.latitude), POINT(76.5222, 9.5916)
    ) / 1000 AS km
FROM
    hospitals h
    JOIN hospital_specialities hs ON h.hospital_id = hs.hospital_id
    JOIN specialities s ON hs.speciality_id = s.speciality_id
WHERE
    s.name = 'Cardiology'
ORDER BY km
LIMIT 5;

-- 4. Every hospital with its specialities
SELECT h.name, s.name AS speciality
FROM
    hospitals h
    JOIN hospital_specialities hs ON h.hospital_id = hs.hospital_id
    JOIN specialities s ON hs.speciality_id = s.speciality_id
ORDER BY h.name, s.name;

-- 5. Comments for one hospital
SELECT h.name, c.comment
FROM
    hospital_comments c
    JOIN hospitals h ON c.hospital_id = h.hospital_id
WHERE
    h.name = 'hospital_A';