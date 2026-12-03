
import os
import time
import pymysql
from flask import Flask, request, jsonify

app = Flask(__name__)

def get_connection():
    return pymysql.connect(
        host=os.getenv("DB_HOST", "mysql"),
        user=os.getenv("DB_USER", "employee_user"),
        password=os.getenv("DB_PASSWORD", "employee_pass123"),
        database=os.getenv("DB_NAME", "employee_db"),
        cursorclass=pymysql.cursors.DictCursor
    )

def initialize_database():
    for attempt in range(30):
        try:
            connection = get_connection()
            with connection.cursor() as cursor:
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS employees (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        name VARCHAR(100) NOT NULL,
                        department VARCHAR(100) NOT NULL,
                        salary DECIMAL(10,2) NOT NULL
                    )
                """)
            connection.commit()
            connection.close()
            print("Employee database table is ready")
            return
        except pymysql.MySQLError as error:
            print(f"Database connection attempt {attempt + 1}: {error}")
            time.sleep(2)

    raise RuntimeError("Could not connect to MySQL")

@app.route("/")
def home():
    return jsonify({"message": "Employee Management API is running"})

@app.route("/health")
def health():
    return jsonify({"status": "UP", "application": "Employee Management"})

@app.route("/employees", methods=["GET"])
def get_employees():
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM employees ORDER BY id")
            employees = cursor.fetchall()
        return jsonify(employees)
    finally:
        connection.close()

@app.route("/employees", methods=["POST"])
def add_employee():
    data = request.get_json(silent=True) or {}
    name = data.get("name")
    department = data.get("department")
    salary = data.get("salary")

    if not name or not department or salary is None:
        return jsonify({"error": "Name, department and salary are required"}), 400

    try:
        salary = float(salary)
        if salary < 0:
            raise ValueError()
    except (ValueError, TypeError):
        return jsonify({"error": "Salary must be a non-negative number"}), 400

    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO employees (name, department, salary) VALUES (%s, %s, %s)",
                (name, department, salary)
            )
            employee_id = cursor.lastrowid
        connection.commit()
        return jsonify({"message": "Employee added", "id": employee_id}), 201
    finally:
        connection.close()

@app.route("/employees/<int:employee_id>", methods=["GET"])
def get_employee(employee_id):
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM employees WHERE id = %s", (employee_id,))
            employee = cursor.fetchone()

        if not employee:
            return jsonify({"error": "Employee not found"}), 404

        return jsonify(employee)
    finally:
        connection.close()

@app.route("/employees/<int:employee_id>", methods=["PUT"])
def update_employee(employee_id):
    data = request.get_json(silent=True) or {}
    name = data.get("name")
    department = data.get("department")
    salary = data.get("salary")

    if not name or not department or salary is None:
        return jsonify({"error": "Name, department and salary are required"}), 400

    try:
        salary = float(salary)
        if salary < 0:
            raise ValueError()
    except (ValueError, TypeError):
        return jsonify({"error": "Salary must be a non-negative number"}), 400

    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "UPDATE employees SET name=%s, department=%s, salary=%s WHERE id=%s",
                (name, department, salary, employee_id)
            )
            updated = cursor.rowcount
        connection.commit()

        if not updated:
            return jsonify({"error": "Employee not found or no changes made"}), 404

        return jsonify({"message": "Employee updated"})
    finally:
        connection.close()

@app.route("/employees/<int:employee_id>", methods=["DELETE"])
def delete_employee(employee_id):
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM employees WHERE id = %s", (employee_id,))
            deleted = cursor.rowcount
        connection.commit()

        if not deleted:
            return jsonify({"error": "Employee not found"}), 404

        return jsonify({"message": "Employee deleted"})
    finally:
        connection.close()

if __name__ == "__main__":
    initialize_database()
    app.run(host="0.0.0.0", port=5000)
