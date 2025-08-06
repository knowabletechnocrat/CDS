import mysql.connector

def get_db_connection():
    # Update with your MySQL credentials
    return mysql.connector.connect(
        host="localhost",
        user="knowabletechnocrat",  # Replace with your MySQL username
        password="Harshit@0103",  # Replace with your MySQL password
        database="manthan"
    )

def validate_admin(username, password):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = "SELECT * FROM admin WHERE username = %s AND password = %s"
    cursor.execute(query, (username, password))
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result is not None

def get_all_admins():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = "SELECT * FROM admin"
    cursor.execute(query)
    admins = cursor.fetchall()
    cursor.close()
    conn.close()
    return admins

def validate_student(username, password):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = "SELECT * FROM students WHERE username = %s AND password = %s"
    cursor.execute(query, (username, password))
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result is not None

def get_all_students():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = "SELECT * FROM students"
    cursor.execute(query)
    admins = cursor.fetchall()
    cursor.close()
    conn.close()
    return students

def validate_vendor(username, password):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = "SELECT * FROM vendors WHERE username = %s AND password = %s"
    cursor.execute(query, (username, password))
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result is not None

def get_all_vendors():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = "SELECT * FROM vendors"
    cursor.execute(query)
    admins = cursor.fetchall()
    cursor.close()
    conn.close()
    return vendors