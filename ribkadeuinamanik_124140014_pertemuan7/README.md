# Tugas Praktikum Pemrograman Aplikasi Web - Pertemuan 7
**Nama:** Ribka Deuina Manik  
**NIM:** 124140014  

REST API manajemen data kategori dan produk menggunakan framework **Python Pyramid**, **SQLAlchemy**, **Alembic**, **Marshmallow**, dan database **PostgreSQL**.

## Fitur Utama
* **Relasi Database (One-to-Many):** Tabel `categories` (induk) dan `products` (anak dengan `category_id` sebagai foreign key).
* **Validasi Input & Serialisasi:** Menggunakan Marshmallow (`CategorySchema`, `ProductSchema`).
* **Service Layer:** Pemisahan logika bisnis dan akses database (`CategoryService`, `ProductService`).
* **CORS Support:** Mendukung akses lintas origin untuk integrasi frontend.
* **Automated Testing:** Unit testing seluruh endpoint CRUD menggunakan `pytest` dan `WebTest`.

## Cara Menjalankan Proyek

1. **Aktifkan Virtual Environment & Masuk ke Folder Proyek**
   ```bash
   .\venv\Scripts\activate
   cd store_api