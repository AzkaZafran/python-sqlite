Proyek ini adalah aplikasi web sederhana yang dibuat dengan Flask dan SQLite.

## Fitur
- CRUD sederhana untuk entitas `Student`.
- Templating menggunakan Flask dan Bootstrap.
- Database menggunakan SQLite.

## Teknologi
- **Flask**: Framework web yang digunakan untuk mengembangkan aplikasi ini.
- **Flask SQLAlchemy**: Digunakan untuk ORM dan manajemen database.
- **Bootstrap**: Digunakan untuk styling dasar.

## Persyaratan
- Python 3.6 atau lebih baru
- Virtual environment untuk isolasi paket

## Instalasi

Ikuti langkah-langkah di bawah ini untuk menginstal dan menjalankan proyek ini secara lokal:

1. **Clone repository** (jika diperlukan):
   ```bash
   git clone <repository-url>
   cd project_folder
   ```

2. **Buat virtual environment**:
   ```bash
   python3 -m venv .venv
   ```

3. **Aktifkan virtual environment (Windows)**:
   ```bash
   . ./.venv/Scripts/activate
   ```

4. **Instal dependensi**:
   ```bash
   pip install flask flask_sqlalchemy
   ```
   ```bash
   pip install python-dotenv
   ```
   ```bash
   pip install bcrypt
   ```
   ```bash
   pip install Flask-WTF
   ```

5. **Buat password dan kunci aplikasi**:
   ```bash
   python generate_hash_pass.py
   ```
   ```bash
   python generate_random_key.py
   ```

6. **Atur environment variable**:
   Copy '.env.example' file dengan nama ".env", lalu atur nilai variabel didalamnya.

5. **Jalankan aplikasi**:
   ```bash
   python app.py
   ```

6. **Akses aplikasi**:
   Buka browser dan akses:
   ```
   http://127.0.0.1:5000
   ```

## Struktur Proyek
- `app.py`: File utama aplikasi yang berisi logika backend Flask.
- `templates/`: Folder untuk file HTML yang digunakan dalam aplikasi.
