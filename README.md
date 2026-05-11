# 📊 HR Management System (Docker + MS SQL Server + Flask)

Aplikasi manajemen SDM sederhana yang dibangun menggunakan **Python Flask** sebagai backend dan **Microsoft SQL Server 2022** yang berjalan di dalam **Docker**. Proyek ini mendemonstrasikan integrasi antara aplikasi web lokal dengan database containerized.

## 🚀 Fitur Utama
- **Containerized Database:** Menggunakan Docker untuk menjalankan MS SQL Server sehingga lingkungan database tetap bersih dan terisolasi.
- **Multi-Page Dashboard:** Memisahkan visualisasi data untuk Karyawan, Lokasi Geografis, dan Standar Gaji.
- **Dynamic Querying:** Implementasi SQL Join kompleks untuk menghubungkan tabel Employees, Jobs, Departments, dan Locations.
- **Status Indicator:** Logika frontend (Jinja2) untuk menampilkan status tanggungan karyawan secara visual.

## 🛠️ Tech Stack
- **Database:** Microsoft SQL Server 2022 (Docker Image)
- **Backend:** Python 3.x, Flask
- **Database Driver:** `pyodbc` (ODBC Driver 17/18)
- **Frontend:** HTML5, Bootstrap 5
- **Infrastructure:** Docker & Docker Compose

## 📋 Prasyarat
Sebelum menjalankan aplikasi, pastikan Anda telah menginstal:
- [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- [Python 3.x](https://www.python.org/)
- [ODBC Driver for SQL Server](https://learn.microsoft.com/en-us/sql/connect/odbc/download-odbc-driver-for-sql-server)

## ⚙️ Cara Menjalankan
1. **Klon Repositori**
   ```bash
   git clone [https://github.com/Dyrenzz/aplikasi-database-tugas-7.git](https://github.com/Dyrenzz/aplikasi-database-tugas-7.git)
   cd aplikasi-database-tugas-7
