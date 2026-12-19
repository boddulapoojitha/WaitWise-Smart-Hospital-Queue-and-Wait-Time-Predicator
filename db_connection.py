

import sqlite3
from datetime import datetime
from settings import DATABASE_PATH


# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_connection():
    connection = sqlite3.connect(
        str(DATABASE_PATH),
        check_same_thread=False
    )
    connection.row_factory = sqlite3.Row
    return connection


# ==========================================
# INITIALIZE DATABASE
# ==========================================

def init_db():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            token TEXT NOT NULL,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            department TEXT NOT NULL,
            symptoms TEXT,
            status TEXT DEFAULT 'Waiting',
            visit_date TEXT NOT NULL,
            created_at TEXT NOT NULL,
            started_at TEXT,
            completed_at TEXT
        )
    """)

    # Check existing database columns
    cursor.execute("PRAGMA table_info(patients)")
    columns = [row["name"] for row in cursor.fetchall()]

    # Fix old database column name
    if "symptoms" not in columns:

        if "symptom" in columns:
            cursor.execute("""
                ALTER TABLE patients
                RENAME COLUMN symptom TO symptoms
            """)
            print("Old symptom column renamed to symptoms.")

        else:
            cursor.execute("""
                ALTER TABLE patients
                ADD COLUMN symptoms TEXT
            """)
            print("Symptoms column added successfully.")

    connection.commit()
    connection.close()


# ==========================================
# REGISTER PATIENT
# ==========================================

def register_patient(name, age, department, symptoms=""):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        today = datetime.now().strftime("%Y-%m-%d")
        current_time = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        # Count today's patients
        cursor.execute("""
            SELECT COUNT(*) FROM patients
            WHERE department = ?
            AND visit_date = ?
        """, (department, today))

        patient_count = cursor.fetchone()[0]

        # Generate queue token
        token = f"{department[:3].upper()}-{patient_count + 1:03d}"

        # Insert patient
        cursor.execute("""
            INSERT INTO patients (
                token,
                name,
                age,
                department,
                symptoms,
                status,
                visit_date,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            token,
            name.strip(),
            int(age),
            department,
            symptoms.strip(),
            "Waiting",
            today,
            current_time
        ))

        connection.commit()

        return token

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


# ==========================================
# GET ALL PATIENTS
# ==========================================

def get_patients():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM patients
        ORDER BY id DESC
    """)

    patients = [dict(row) for row in cursor.fetchall()]

    connection.close()
    return patients


# ==========================================
# GET PATIENT BY ID
# ==========================================

def get_patient_by_id(patient_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM patients
        WHERE id = ?
    """, (patient_id,))

    row = cursor.fetchone()

    connection.close()

    return dict(row) if row else None


# ==========================================
# GET LIVE QUEUE
# ==========================================

def get_queue(department):
    connection = get_connection()
    cursor = connection.cursor()

    today = datetime.now().strftime("%Y-%m-%d")

    cursor.execute("""
        SELECT * FROM patients
        WHERE department = ?
        AND visit_date = ?
        AND status IN ('Waiting', 'In Consultation')
        ORDER BY id ASC
    """, (department, today))

    queue = [dict(row) for row in cursor.fetchall()]

    connection.close()
    return queue


# ==========================================
# UPDATE PATIENT STATUS
# ==========================================

def update_patient_status(patient_id, new_status):

    allowed_statuses = [
        "Waiting",
        "In Consultation",
        "Completed",
        "Cancelled"
    ]

    if new_status not in allowed_statuses:
        raise ValueError("Invalid patient status.")

    connection = get_connection()

    try:
        cursor = connection.cursor()

        current_time = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        if new_status == "In Consultation":

            cursor.execute("""
                UPDATE patients
                SET status = ?, started_at = ?
                WHERE id = ?
            """, (new_status, current_time, patient_id))

        elif new_status == "Completed":

            cursor.execute("""
                UPDATE patients
                SET status = ?, completed_at = ?
                WHERE id = ?
            """, (new_status, current_time, patient_id))

        else:

            cursor.execute("""
                UPDATE patients
                SET status = ?
                WHERE id = ?
            """, (new_status, patient_id))

        connection.commit()

        return cursor.rowcount > 0

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


# ==========================================
# DELETE PATIENT
# ==========================================

def delete_patient(patient_id):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM patients
            WHERE id = ?
        """, (patient_id,))

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()


# ==========================================
# DEPARTMENT STATISTICS
# ==========================================

def get_department_statistics():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT department,
               COUNT(*) AS total_patients
        FROM patients
        GROUP BY department
    """)

    statistics = [
        dict(row) for row in cursor.fetchall()
    ]

    connection.close()
    return statistics


# ==========================================
# TEST DATABASE
# ==========================================

if __name__ == "__main__":

    init_db()

    print("================================")
    print("WAITWISE DATABASE CHECK")
    print("================================")

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("PRAGMA table_info(patients)")

    for column in cursor.fetchall():
        print(column["name"])

    connection.close()

    print("\nDatabase initialized successfully!")
