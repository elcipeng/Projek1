# Fiscal Career Week

Website career event (Django + Tailwind CDN + Alpine.js) untuk KOSTAF FIA UI.
Desain editorial — dominan putih/cream dengan aksen bold (rose/crimson).

## Stack
- **Django 5.2** + **SQLite**
- **Tailwind CSS** (via CDN) + **Alpine.js** (via CDN)
- **Pillow** untuk upload gambar (logo, bukti pembayaran)

## Struktur Project
```
config/      → settings, urls, wsgi
accounts/    → custom User (role: admin/mahasiswa/perusahaan), auth, dashboard
core/        → home + Main Event + Pre Event + management command seed_demo
companies/   → CompanyProfile, JobPosting
careerhub/   → ReferralCode (gate), Application (apply + upload PDF)
events/      → EventRegistration
templates/   → base.html + semua halaman
static/, media/
```

## Cara Menjalankan (lokal)
```bash
# 1. (opsional) buat virtualenv
python -m venv venv
venv\Scripts\activate            # Windows
# source venv/bin/activate       # macOS/Linux

# 2. install dependency
pip install -r requirements.txt

# 3. migrasi database
python manage.py migrate

# 4. isi data demo (admin, perusahaan, mahasiswa, lowongan, referral code)
python manage.py seed_demo

# 5. jalankan server
python manage.py runserver
```
Buka http://127.0.0.1:8000

## Akun Demo (dari `seed_demo`)
| Role       | Username    | Password        |
|------------|-------------|-----------------|
| Admin      | `admin`     | `admin12345`    |
| Perusahaan | `perusahaan`| `company12345`  |
| Mahasiswa  | `mahasiswa` | `mahasiswa12345`|

**Referral code Career Hub:** `FCW2025`

## Alur Fitur (MVP)
1. **Home** — hero, about, timeline, testimonial, footer sponsor.
2. **Auth** — login + register mahasiswa. Setelah login diarahkan ke dashboard sesuai role.
3. **Career Hub** — wajib masukkan referral code dulu → baru lihat daftar lowongan → detail → lamar (upload CV & motivation letter PDF).
4. **Admin** — `/admin/` (Django admin) untuk kelola semua data.

## Catatan
- Buat superuser sendiri: `python manage.py createsuperuser`
- Company Profile & Job Posting dikelola lewat Django Admin (atau akun perusahaan).
