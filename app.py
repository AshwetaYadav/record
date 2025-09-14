from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

# MySQL Configuration
db_config = {
    "host": "localhost",
    "user": "root",
    "password": "root",
    "database": "doctor_portal"
}

def get_connection():
    return mysql.connector.connect(**db_config)

# ---------- HOME ----------
@app.route('/')
def index():
    return render_template('index.html')

# ---------- DOCTORS ----------
@app.route('/doctors')
def doctors():
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM doctors")
    data = cur.fetchall()
    conn.close()
    return render_template('doctors.html', doctors=data)

@app.route('/add_doctor', methods=['POST'])
def add_doctor():
    name = request.form['name']
    specialty = request.form['specialty']
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO doctors (name, specialty) VALUES (%s,%s)", (name, specialty))
    conn.commit()
    conn.close()
    return redirect(url_for('doctors'))

@app.route('/edit_doctor/<int:id>', methods=['GET', 'POST'])
def edit_doctor(id):
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    if request.method == 'POST':
        name = request.form['name']
        specialty = request.form['specialty']
        cur.execute("UPDATE doctors SET name=%s, specialty=%s WHERE id=%s",
                    (name, specialty, id))
        conn.commit()
        conn.close()
        return redirect(url_for('doctors'))
    cur.execute("SELECT * FROM doctors WHERE id=%s", (id,))
    doctor = cur.fetchone()
    conn.close()
    return render_template('edit_doctor.html', doctor=doctor)

@app.route('/delete_doctor/<int:id>')
def delete_doctor(id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM doctors WHERE id=%s", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('doctors'))

# ---------- PATIENTS ----------
@app.route('/patients')
def patients():
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM patients")
    data = cur.fetchall()
    conn.close()
    return render_template('patients.html', patients=data)

@app.route('/add_patient', methods=['POST'])
def add_patient():
    name = request.form['name']
    age = request.form['age']
    diagnosis = request.form['diagnosis']
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO patients (name, age, diagnosis) VALUES (%s,%s,%s)",
                (name, age, diagnosis))
    conn.commit()
    conn.close()
    return redirect(url_for('patients'))

@app.route('/edit_patient/<int:id>', methods=['GET', 'POST'])
def edit_patient(id):
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        diagnosis = request.form['diagnosis']
        cur.execute("UPDATE patients SET name=%s, age=%s, diagnosis=%s WHERE id=%s",
                    (name, age, diagnosis, id))
        conn.commit()
        conn.close()
        return redirect(url_for('patients'))
    cur.execute("SELECT * FROM patients WHERE id=%s", (id,))
    patient = cur.fetchone()
    conn.close()
    return render_template('edit_patient.html', patient=patient)

@app.route('/delete_patient/<int:id>')
def delete_patient(id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM patients WHERE id=%s", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('patients'))

if __name__ == '__main__':
    app.run(debug=True)
