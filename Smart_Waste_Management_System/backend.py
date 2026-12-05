import pandas as pd
from database import get_connection

VALID_STATUSES = {"Pending", "In Progress", "Completed"}

def create_report(reporter, waste_type, location, quantity, description, preferred_date):
    with get_connection() as connection:
        cursor = connection.execute("""
            INSERT INTO waste_reports
            (reporter, waste_type, location, quantity, description, preferred_date)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (reporter, waste_type, location, quantity, description, preferred_date))
        connection.commit()
        return cursor.lastrowid

def fetch_reports():
    with get_connection() as connection:
        return pd.read_sql_query(
            "SELECT * FROM waste_reports ORDER BY id DESC",
            connection
        )

def update_report_status(report_id, status):
    if status not in VALID_STATUSES:
        raise ValueError("Invalid request status.")
    with get_connection() as connection:
        connection.execute(
            "UPDATE waste_reports SET status = ? WHERE id = ?",
            (status, report_id)
        )
        connection.commit()

def delete_report(report_id):
    with get_connection() as connection:
        connection.execute(
            "DELETE FROM waste_reports WHERE id = ?",
            (report_id,)
        )
        connection.commit()

def get_dashboard_summary():
    reports = fetch_reports()
    total = len(reports)
    if total == 0:
        return {"total": 0, "pending": 0, "in_progress": 0, "completed": 0}
    return {
        "total": total,
        "pending": int((reports["status"] == "Pending").sum()),
        "in_progress": int((reports["status"] == "In Progress").sum()),
        "completed": int((reports["status"] == "Completed").sum())
    }

def export_reports():
    reports = fetch_reports()
    return reports.to_csv(index=False).encode("utf-8")
