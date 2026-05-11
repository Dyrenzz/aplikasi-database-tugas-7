from flask import Flask, render_template
import pyodbc

app = Flask(__name__)

CONN_STR = (
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=localhost,1433;'
    'DATABASE=company;'
    'UID=sa;'
    'PWD=!Admin1234;'
)

def fetch_data(query):
    conn = pyodbc.connect(CONN_STR)
    cursor = conn.cursor()
    cursor.execute(query)
    data = cursor.fetchall()
    conn.close()
    return data

@app.route('/')
def menu_utama():
    # Halaman awal hanya menampilkan pilihan menu
    return render_template('karyawan.html', employees=[]) 

@app.route('/view-karyawan')
def view_karyawan():
    sql = """
        SELECT CONCAT(E.first_name, ' ',E.last_name) as 'Nama Lengkap',
        CASE
            WHEN COUNT(D.dependent_id) >= 1 THEN 'Ada'
            ELSE 'Tidak ada'
        END as 'Status Tanggungan'
        FROM employees as E
        FULL OUTER JOIN dependents as D ON E.employee_id=D.employee_id
        GROUP BY CONCAT(E.first_name, ' ',E.last_name)
        ORDER BY 'Nama Lengkap'
    """
    data = fetch_data(sql)
    return render_template('karyawan.html', employees=data)

@app.route('/view-geografis')
def view_geografis():
    sql = """
        select r.region_name as nama_region, c.country_name as nama_negara, count(d.department_id) as jumlah_departemen from departments d 
        full join locations l on d.location_id = l.location_id
        full join countries c on c.country_id = l.country_id
        full join regions r on r.region_id = c.region_id
        group by r.region_name, c.country_name
        order by jumlah_departemen desc
    """
    data = fetch_data(sql)
    return render_template('geografis.html', locations=data)

@app.route('/view-gaji')
def view_gaji():
    sql = """
        select concat(e.first_name,' ', e.last_name) as Nama_Lengkap, e.salary, abs(max_salary-salary) as salary_gap from employees e
        join jobs j on e.job_id = j.job_id
    """
    data = fetch_data(sql)
    return render_template('gaji.html', jobs=data)

if __name__ == '__main__':
    app.run(debug=True)