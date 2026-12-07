# Tugas Pertemuan 7 - Library API

Nama: Eka Putri Azhari Ritonga
NIM: 123140028

REST API sederhana untuk pengelolaan data perpustakaan menggunakan Pyramid, SQLAlchemy, Alembic, Marshmallow, dan PostgreSQL.

## Relasi Model
Ada 2 tabel yang saling berelasi (One-to-Many):
- `categories`: id, name, description, is_active, created_at, updated_at
- `books`: id, title, author, isbn, published_year, stock, description, category_id, is_active, created_at, updated_at

Satu kategori (`Category`) bisa punya banyak buku (`Book`), dihubungkan lewat foreign key `category_id` ke `categories.id`.

## Cara Instalasi
1. Buat dan aktifkan virtual environment, lalu install dependensi:
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
cd library_api
pip install -e ".[testing]"
pip install "sqlalchemy>=2.0.31" "psycopg[binary]" "psycopg2-binary>=2.9.10" python-dotenv "marshmallow>=3.19.0,<4.0.0"
```

2. Buat database `library_api_db` di PostgreSQL, lalu buat file `.env` di dalam folder `library_api/`:
```env
DB_USER=postgres
DB_PASSWORD=password_postgres
DB_HOST=localhost
DB_PORT=5432
DB_NAME=library_api_db
APP_SECRET=supersecretkey
DEBUG=true
```

## Migrasi Database & Seeding
```powershell
alembic -c development.ini upgrade head
python -m library_api.scripts.initialize_db
```

## Menjalankan Server
```powershell
pserve development.ini
```
Server berjalan di `http://localhost:6543`.
Endpoint yang tersedia:
- `/api/v1/categories` (GET, POST)
- `/api/v1/categories/{id}` (GET, PUT, DELETE)
- `/api/v1/books` (GET, POST)
- `/api/v1/books/{id}` (GET, PUT, DELETE)

## Menjalankan Unit Test
```powershell
pytest tests/test_library_api.py
```