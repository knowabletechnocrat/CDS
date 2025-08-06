from flask import Flask, render_template, redirect, url_for, request, session, flash
from database import validate_admin, validate_vendor, validate_student, get_db_connection

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# Dummy admin, vendor, student validation (replace with actual database logic)
admins = {
    'harshit24': 'Harshit@admin123'
}

vendors = {
    'tea_vendor': 'fresh_tea',
}

students = {
    'BCS23076': '03112004'
}

# Home Route
@app.route('/')
def home():
    return render_template('index.html')  # This is your homepage template

# Admin Login Route
@app.route('/admin-login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if admins.get(username) == password:
            session['admin'] = username
            flash('Login successful', 'success')
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid credentials, please try again', 'danger')
    
    return render_template('admin_login.html')

# Add new coupon details page
@app.route('/add-coupon', methods=['GET', 'POST'])
def add_coupon():
    if 'admin' not in session:
        flash('You need to log in as an admin to access this page', 'danger')
        return redirect(url_for('admin_login'))
    
    if request.method == 'POST':
        course = request.form['course']
        branch = request.form['branch']
        cen = request.form['cen']
        name = request.form['name']
        dob = request.form['dob']

        # Insert data into the database
        try:
            connection = get_db_connection()
            cursor = connection.cursor()
            cursor.execute("""
                INSERT INTO student_details (Course, Branch, CEN, Name, DOB)
                VALUES (%s, %s, %s, %s, %s)
            """, (course, branch, cen, name, dob))
            connection.commit()
            flash('Student details added successfully', 'success')
        except Exception as e:
            flash(f'Error adding student details: {e}', 'danger')
        finally:
            cursor.close()
            connection.close()

    return render_template('add_coupon.html')

# Route to display student details
@app.route('/manage-data')
def manage_data():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM student_details")
    students = cursor.fetchall()

    # Debugging: Print fetched records to the console
    print("Fetched students:", students)

    cursor.close()
    connection.close()

    return render_template('manage_data.html', students=students)

# Route to delete a student record
@app.route('/delete-student', methods=['POST'])
def delete_student():
    cen = request.form['CEN']

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("DELETE FROM student_details WHERE CEN = %s", (cen,))
    connection.commit()

    cursor.close()
    connection.close()

    return redirect('/manage-data')

@app.route('/print-coupons')
def print_coupon():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT name, course, branch, cen FROM student_details")
    students = cursor.fetchall()
    cursor.close()
    conn.close()
    
    return render_template('print_coupon.html', students=students)

# Vendor Login Route
@app.route('/vendor-login', methods=['GET', 'POST'])
def vendor_login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if vendors.get(username) == password:
            session['vendor'] = username
            flash('Login successful', 'success')
            return redirect(url_for('vendor_dashboard'))
        else:
            flash('Invalid credentials, please try again', 'danger')
    
    return render_template('vendor_login.html')

# Vendor Dashboard Route
@app.route('/vendor-dashboard')
def vendor_dashboard():
    if 'vendor' not in session:
        flash('You need to log in as a vendor to access this page', 'danger')
        return redirect(url_for('vendor_login'))
    return render_template('vendor_dashboard.html')

@app.route('/vendor-coupons')
def vendor_coupons():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM student_details WHERE balance > 0")
    students = cursor.fetchall()
    conn.close()
    return render_template('vendor_coupons.html', students=students)

@app.route('/deduct_balance', methods=['POST'])
def deduct_balance():
    cen = request.form['cen']
    amount = int(request.form['amount'])
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE student_details SET balance = balance - %s WHERE cen = %s", (amount, cen))
    conn.commit()
    conn.close()
    
    return redirect(url_for('vendor_coupons'))

@app.route('/sold-coupons')
def sold_coupons():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT cen, name, course, branch, (100 - balance) AS amount_deducted FROM student_details WHERE balance < 100")
    sold_students = cursor.fetchall()
    conn.close()
    return render_template('sold_coupons.html', sold_students=sold_students)

# Student Login Route
@app.route('/student-login', methods=['GET', 'POST'])
def student_login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if students.get(username) == password:
            session['student'] = username
            flash('Login successful', 'success')
            return redirect(url_for('student_dashboard'))
        else:
            flash('Invalid credentials, please try again', 'danger')
    
    return render_template('student_login.html')

# Admin Dashboard Route
@app.route('/admin-dashboard')
def admin_dashboard():
    if 'admin' not in session:
        flash('You need to log in as an admin to access this page', 'danger')
        return redirect(url_for('admin_login'))
    
    return render_template('admin_dashboard.html')

@app.route('/student-dashboard')
def student_dashboard():
    if 'student' not in session:
        flash('You need to log in as a student to access this page', 'danger')
        return redirect(url_for('student_login'))
    return render_template('student_dashboard.html')

# Student Coupon Details Page
@app.route('/student-coupon')
def student_coupon():
    if 'student_logged_in' not in session:
        return redirect(url_for('student_login'))  # Redirect to login if not logged in

    student_id = session['student_id']  # Get student CEN from session
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM student_details WHERE CEN = %s", (student_id,))
    student = cursor.fetchone()
    conn.close()

    if not student:
        return "Student details not found", 404

    return render_template('student_coupon.html', student=student)

@app.route('/student-logout')
def student_logout():
    session.pop('student', None)
    flash('Logged out successfully', 'success')
    return redirect(url_for('student_login'))


# Admin Logout Route
@app.route('/admin-logout', methods=['POST'])
def admin_logout():
    session.pop('admin', None)
    flash('You have been logged out', 'info')
    return redirect(url_for('admin_login'))

# Vendor Logout Route
@app.route('/vendor-logout', methods=['GET'])
def vendor_logout():
    session.pop('vendor', None)
    flash('Logged out successfully', 'success')
    return redirect(url_for('vendor_login'))

if __name__ == '__main__':
    app.run(host='0.0.0.0',debug=True)
