# LibraryAPI - Pertemuan 7

## Identitas
- Nama : Raisa Fazila Faisal
- NIM  : 124140006

## Deskripsi
Backend REST API manajemen perpustakaan memakai Pyramid, SQLAlchemy, Alembic, Marshmallow, dan PostgreSQL.

## Relasi Model
Relasi one-to-many antara `Author` dan `Book`:
- Satu `Author` dapat memiliki banyak `Book`.
- Setiap `Book` dimiliki satu `Author` lewat foreign key `books.author_id` yang mengacu ke `authors.id`.
- Di SQLAlchemy: `Author.books` dan `Book.author` memakai `relationship` dengan `back_populates`.

Aturan bisnis:
- Buku dihapus dengan soft delete (`is_active = False`).
- Author tidak bisa dihapus selama masih punya buku aktif.
- ISBN harus unik dan `author_id` harus valid.

## Instalasi
1. Buat dan aktifkan virtual environment:
py -3.11 -m venv venv
venv\Scripts\Activate.ps1
2. Pasang dependensi:
pip install -e ".[testing]"
pip install "sqlalchemy>=2.0.31,<2.1" "psycopg2-binary>=2.9.10" python-dotenv "marshmallow>=3.19.0,<4.0.0"
3. Buat database PostgreSQL:
psql -U postgres -h localhost -c "CREATE DATABASE library_api_db;"


## Konfigurasi .env
Buat file `.env` di folder yang sama dengan `development.ini`:
DB_USER=postgres
DB_PASSWORD=password_anda
DB_HOST=localhost
DB_PORT=5432
DB_NAME=library_api_db
APP_SECRET=supersecretkey
DEBUG=true


## Migrasi Alembic
alembic -c development.ini revision --autogenerate -m "Create author and book models"
alembic -c development.ini upgrade head
python -m library_api.scripts.initialize_db


## Menjalankan Server
pserve development.ini
Server berjalan di http://localhost:6543

## Endpoint
| Method | Endpoint | Fungsi |
|---|---|---|
| GET | /api/v1/authors | Daftar author |
| POST | /api/v1/authors | Buat author |
| GET | /api/v1/authors/{id} | Detail author |
| PUT | /api/v1/authors/{id} | Ubah author |
| DELETE | /api/v1/authors/{id} | Hapus author (ditolak jika punya buku aktif) |
| GET | /api/v1/books | Daftar buku aktif |
| POST | /api/v1/books | Buat buku |
| GET | /api/v1/books/{id} | Detail buku |
| PUT | /api/v1/books/{id} | Ubah buku |
| DELETE | /api/v1/books/{id} | Soft delete buku |

## Menjalankan Test
pytest tests/test_api.py -v
