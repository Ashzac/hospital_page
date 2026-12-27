import os

import mysql.connector


def get_hospital_dict():
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.environ["DB_PASSWORD"],
        database="healthcare",
    )
    cursor = db.cursor()

    hospitals = {}

    
    cursor.execute(
        """
        SELECT hospital_id, name, district, latitude, longitude, staff
        FROM hospitals
        ORDER BY hospital_id
        """
    )
    for hospital_id, name, district, latitude, longitude, staff in cursor.fetchall():
        hospitals[hospital_id] = {
            "name": name,
            "info": {
                "specializations": [],
                "location": district,
                "location_range": {
                    "latitude": float(latitude),
                    "longitude": float(longitude),
                },
                "staff": staff,
                "comments": [],
            },
        }

    
    cursor.execute(
        """
        SELECT hs.hospital_id, s.name
        FROM hospital_specialities hs
        JOIN specialities s ON hs.speciality_id = s.speciality_id
        ORDER BY hs.hospital_id, s.speciality_id
        """
    )
    for hospital_id, speciality in cursor.fetchall():
        hospitals[hospital_id]["info"]["specializations"].append(speciality)

    
    cursor.execute(
        """
        SELECT hospital_id, comment
        FROM hospital_comments
        ORDER BY comment_id
        """
    )
    for hospital_id, comment in cursor.fetchall():
        hospitals[hospital_id]["info"]["comments"].append(comment)

    cursor.close()
    db.close()

    
    return [{h["name"]: h["info"]} for h in hospitals.values()]


if __name__ == "__main__":
    data = get_hospital_dict()
    print(len(data), "hospitals")
    print(data[0])