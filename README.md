
# Rekap & Klasifikasi Laporan Kegiatan Organisasi / UKM

Purwarupa aplikasi berbasis kecerdasan buatan (AI) untuk proyek **Kelompok 4**. Sistem menerima laporan naratif bebas dari panitia atau divisi organisasi mahasiswa/UKM, kemudian mengekstrak progres, kendala, dan kebutuhan tindak lanjut menjadi JSON terstruktur melalui API LLM. Pada Sprint 2, sistem dikembangkan menggunakan Streamlit agar pengguna dapat mengakses fitur rekap dan klasifikasi laporan melalui antarmuka web.


> **Catatan Ruang Lingkup Sprint 2:**
> Proyek ini merupakan pengembangan dari Sprint 1 dengan
> mengintegrasikan modul logika inti (core.py) ke dalam
> antarmuka web berbasis Streamlit (app.py).
> Pengguna dapat memasukkan laporan kegiatan melalui
> browser dan melihat hasil rekap dalam tampilan yang
> mudah dipahami.

---

## Tujuan dan Fungsi Sistem

Pengurus inti kesulitan memantau progres, kendala lapangan, dan tindak lanjut dari laporan kegiatan yang ditulis bebas. Sistem merangkum laporan menjadi satu objek JSON murni dengan tepat empat atribut:

- `nama_kegiatan_atau_divisi`: Nama kegiatan atau divisi yang disebutkan dalam laporan.
- `ringkasan_progres`: Ringkasan progres yang didukung oleh laporan.
- `status_kendala`: `"Ada"`, `"Tidak Ada"`, atau `"Tidak Diketahui"`.
- `kebutuhan_tindak_lanjut`: Tindak lanjut yang disebutkan dalam laporan, atau `"Tidak Diketahui"` jika tidak tersedia.

Sistem tidak mengarang kendala atau rincian anggaran yang tidak disebutkan. Pengurus inti harus meninjau hasil ekstraksi sebelum digunakan dalam rekap kegiatan.

---

## Teknologi yang Digunakan

- **Python 3.10+** (direkomendasikan)
- **`requests`** — pengiriman permintaan HTTP POST nyata ke endpoint API LLM OpenAI-compatible
- **`python-dotenv`** — pembacaan konfigurasi lokal dari file `.env`
- **`Streamlit`** — pembuatan antarmuka aplikasi berbasis web.
- **`unittest` & `json`** (pustaka standar Python) — pengujian unit non-API, parsing, dan validasi JSON

---

## Struktur Repository

```text


RekapDanKlasifikasi/
│
├── tests/
│   └── test_core.py                   # Pengujian unit core.py
│
├── .env.example                       # Template konfigurasi API
├── .gitignore                         # Daftar file yang diabaikan Git
│
├── core.py                            # Modul inti AI dari Sprint 1
├── mulai.py                           # Peluncur program melalui terminal
├── app.py                             # Antarmuka web Streamlit Sprint 2
│
├── KANBAN.md                          # Papan Kanban pekerjaan proyek
├── README.md                          # Dokumentasi proyek
└── requirements.txt                   # Daftar dependensi Python

```

*(File `.env` dan folder `.venv/` dibuat secara lokal di komputer masing-masing dan tidak dimasukkan ke Git.)*

---

## Prasyarat Instalasi

1. **Python 3.10 atau lebih baru** terpasang dan tersedia di terminal (`python --version`).
2. **Git** terpasang untuk mengelola dan menyinkronkan repository tim.
3. **API Key LLM** aktif dari provider yang mendukung endpoint OpenAI-compatible Chat Completions (misalnya OpenAI, Groq, OpenRouter, atau endpoint kompatibel lainnya).

---


## Panduan Cepat Setelah `git clone` (Untuk Anggota Kelompok)

Setelah mengunduh repository melalui GitHub, anggota kelompok perlu menyiapkan lingkungan Python, memasang dependensi, dan mengatur API Key secara lokal.

### Langkah Instalasi (Windows PowerShell)

```powershell
git clone https://github.com/cica03/Rekap-Laporan-Organisasi.git

cd Rekap-Laporan-Organisasi

python -m venv .venv

.\.venv\Scripts\Activate.ps1

python -m pip install -r requirements.txt

Copy-Item .env.example .env
```

Selanjutnya, buka file `.env` dan isi `LLM_API_KEY` menggunakan API Key masing-masing anggota kelompok.

Setelah konfigurasi selesai, jalankan aplikasi web menggunakan:

```bash
python -m streamlit run app.py
```

Buka browser melalui alamat:

```text
http://localhost:8501
```

**Catatan:** Perintah `python mulai.py` tetap tersedia untuk menjalankan program CLI Sprint 1 melalui terminal. Untuk menggunakan antarmuka web Sprint 2, gunakan `python -m streamlit run app.py`.
 
---

## Cara Membuat dan Mengaktifkan Virtual Environment

Buat virtual environment `.venv` di folder root proyek:

### Windows PowerShell
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
*(Jika PowerShell memblokir eksekusi skrip, jalankan `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` terlebih dahulu.)*

### Windows Command Prompt (CMD)
```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

### Linux / macOS
```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

## Instalasi Dependensi

Pastikan virtual environment `.venv` sudah aktif, lalu jalankan:

```bash
pip install -r requirements.txt
```

---

## Konfigurasi Environment (`.env`)

1. Salin `.env.example` menjadi `.env`:
   - **Windows PowerShell:**
     ```powershell
     Copy-Item .env.example .env
     ```
   - **Windows CMD:**
     ```cmd
     copy .env.example .env
     ```
   - **Linux / macOS:**
     ```bash
     cp .env.example .env
     ```

2. Buka file `.env` di editor lokal Anda dan isi konfigurasi berikut (jangan pernah menuliskan API key asli ke `README.md`, kode sumber, atau chat):

| Variabel | Wajib | Nilai Default Aman | Penjelasan |
| --- | --- | --- | --- |
| `LLM_API_KEY` | Ya | *(tidak ada — isi sendiri)* | API key rahasia dari provider LLM Anda. |
| `LLM_BASE_URL` | Tidak | `https://api.openai.com/v1` | Base URL endpoint OpenAI-compatible (atau URL lengkap `/chat/completions`). |
| `LLM_MODEL` | Tidak | `gpt-4o-mini` | Nama model yang tersedia pada provider pilihan Anda. |
| `LLM_TIMEOUT_SECONDS` | Tidak | `30` | Batas waktu tunggu permintaan API dalam detik (harus `> 0`). |
| `LLM_USE_JSON_MODE` | Tidak | `false` | Ubah ke `true` hanya jika provider/model mendukung `response_format={"type": "json_object"}`. |

---

## Cara Menjalankan Program (`python core.py`)

Dengan virtual environment aktif dan `.env` terisi, jalankan:

```bash
python core.py
```
---

### Cara Memasukkan Laporan Multi-Baris di Terminal
1. Ketik atau tempel (*paste*) laporan kegiatan organisasi/UKM di terminal.
2. Untuk mengakhiri input dan mulai memproses:
   - Tekan **Enter** pada baris kosong setelah baris terakhir laporan, **atau**
   - Ketik `END` pada baris baru lalu tekan **Enter**, **atau**
   - Tekan tombol EOF (`Ctrl+Z` lalu `Enter` di Windows, atau `Ctrl+D` di Linux/macOS).
3. Program akan mengirim laporan ke API LLM dan menampilkan hasil JSON yang sudah divalidasi dengan `json.dumps(..., ensure_ascii=False, indent=2)`.

---

## Menjalankan Antarmuka Web Sprint 2 (Streamlit)

Pada Sprint 2, proyek dikembangkan menggunakan Streamlit agar pengguna dapat mengakses sistem melalui browser tanpa harus menjalankan program melalui terminal secara langsung.

### Langkah Menjalankan Aplikasi

1. Buka folder proyek di Visual Studio Code.
2. Buka Terminal.
3. Aktifkan virtual environment.

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

4. Pasang dependensi yang dibutuhkan:

```bash
python -m pip install -r requirements.txt
```

5. Pastikan file `.env` tersedia dan API Key sudah diisi secara lokal.

6. Jalankan aplikasi:

```bash
python -m streamlit run app.py
```

7. Buka browser melalui alamat:

```text
http://localhost:8501
```

### Fitur Antarmuka Aplikasi

- Input laporan kegiatan organisasi atau UKM.
- Tombol contoh laporan.
- Tombol Analisis Laporan.
- Indikator loading selama AI memproses laporan.
- Tampilan empat hasil rekap.
- Peringatan apabila input laporan kosong.
- Pengingat verifikasi oleh pengurus inti.
- Tampilan data teknis JSON melalui expander.

### Pembagian Fungsi File

- `core.py`: Mengelola logika utama AI, pemanggilan API, dan validasi hasil JSON.
- `app.py`: Mengelola tampilan aplikasi dan interaksi pengguna menggunakan Streamlit.
- `mulai.py`: Menyiapkan virtual environment, dependensi, dan konfigurasi `.env`, kemudian menjalankan `core.py` melalui terminal.

### Catatan

File `.env` tidak boleh diunggah ke GitHub.

Hasil analisis AI wajib ditinjau kembali oleh pengurus inti sebelum digunakan dalam rekap kegiatan.

---

## Cara Menggunakan `rekap_laporan_kegiatan(laporan)` dari Modul Python Lain

Fungsi publik `rekap_laporan_kegiatan(laporan: str) -> dict[str, str]` dapat diimpor langsung oleh modul lain tanpa memicu CLI:

```python
from core import CoreError, rekap_laporan_kegiatan

laporan = (
    "Kegiatan: Seminar literasi. Divisi Acara sudah menyelesaikan susunan acara "
    "dan pemesanan tempat. Kendala: tempat belum dikonfirmasi. Tindak lanjut: "
    "hubungi pengelola gedung besok."
)

try:
    hasil = rekap_laporan_kegiatan(laporan)
    print(hasil)
except (CoreError, ValueError, TypeError) as err:
    print(f"Terjadi kesalahan: {err}")
```

---

## Cara Menjalankan Pengujian

### 1. Pengujian Unit Otomatis (Non-API)
Untuk memeriksa validasi input, konfigurasi, parsing/validasi JSON, dan penanganan error HTTP/jaringan (tanpa memanggil API nyata):

```bash
python -m unittest discover -s tests -v
```

### 2. Pengujian Manual End-to-End melalui API Nyata (`U1`–`U3`)
Uji unit tidak menggantikan uji API nyata. Setelah `.env` diisi API key yang valid, jalankan `python core.py` dan uji laporan kegiatan dengan variasi berikut:

- **U1 — Laporan lengkap:** nama kegiatan/divisi, progres, kendala, dan tindak lanjut tertulis.
- **U2 — Informasi sebagian:** progres disebutkan, tetapi kendala atau tindak lanjut tidak dijelaskan.
- **U3 — Minim detail:** laporan singkat/ambigu; informasi yang tidak didukung harus `"Tidak Diketahui"`.

Tinjau keluaran JSON dan catat hasil aktualnya sebelum digunakan dalam rekap.

---

## Penanganan Error Umum

- **API key belum diisi / masih placeholder (`ConfigurationError`):**
  Pastikan file `.env` sudah dibuat dari `.env.example` dan `LLM_API_KEY` berisi kunci aktif, bukan `your_api_key_here`.
- **Autentikasi ditolak (`HTTP 401` / `403`):**
  Periksa apakah `LLM_API_KEY` masih berlaku dan sesuai dengan `LLM_BASE_URL` provider yang digunakan.
- **Permintaan timeout (`LLMAPIError`):**
  Koneksi lambat atau server belum merespons dalam batas `LLM_TIMEOUT_SECONDS`. Naikkan nilai timeout (misalnya `45` atau `60`) dan periksa koneksi internet.
- **Koneksi gagal (`ConnectionError`):**
  Periksa koneksi jaringan lokal dan pastikan `LLM_BASE_URL` diawali `http://` atau `https://` serta ditulis dengan benar.
- **Respons JSON tidak valid (`ResponseValidationError`):**
  Model mengeluarkan teks di luar JSON murni, Markdown fence, kunci kurang/berlebih, atau nilai non-string. Coba ulangi atau gunakan model yang lebih patuh instruksi JSON (atau aktifkan `LLM_USE_JSON_MODE=true` jika didukung provider).

---

## Peringatan Keamanan

> **PERINGATAN:**
> - **JANGAN PERNAH** mengunggah, melakukan `git add`, atau meng-commit file `.env` ke GitHub.
> - **JANGAN PERNAH** menyalin API key asli ke `README.md`, `core.py`, commit message, chat, atau tangkapan layar (*screenshot*) pengumpulan tugas.
> - Selalu jalankan `git status` sebelum `git commit`
  untuk memastikan hanya file yang aman dan diperlukan
  yang akan diunggah ke repository GitHub.

  ---