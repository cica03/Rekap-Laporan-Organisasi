# Rekap & Klasifikasi Laporan Kegiatan Organisasi / UKM

Purwarupa logika inti (*core logic*) untuk proyek **Kelompok 4**. Sistem menerima laporan naratif bebas dari panitia atau divisi organisasi mahasiswa/UKM, lalu mengekstrak progres, kendala, dan kebutuhan tindak lanjut menjadi JSON terstruktur melalui API LLM.

> **Catatan Ruang Lingkup Sprint 1:** Proyek ini berfokus pada modul otak sistem (`core.py`), pengelolaan kredensial yang aman, dan pengujian terstruktur di terminal. Antarmuka web/UI (seperti Streamlit) ditunda ke Sprint 2.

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
- **`unittest` & `json`** (pustaka standar Python) — pengujian unit non-API, parsing, dan validasi JSON

---

## Struktur Repository

```text
RekapDanKlasifikasi/
├── .env.example                       # Template variabel environment (tanpa API key asli)
├── .gitignore                         # Daftar file/folder yang diabaikan Git (.env, .venv, dll.)
├── KANBAN.md                          # Papan Kanban 10 kartu Sprint 1
├── Lembar Tugas Proyek Sprint 1.pdf   # Lembar kerja resmi MK230 Sprint 1
├── README.md                          # Dokumentasi proyek dan panduan menjalankan program
├── SLIDE_PRESENTASI_SPRINT_1.md       # Materi presentasi Sprint 1
├── core.py                            # Modul inti rekap laporan + antarmuka CLI
├── mulai.py                           # Peluncur otomatis 1 perintah (.venv, deps, .env -> core.py)
├── requirements.txt                   # Daftar dependensi minimum Python
└── tests/
    └── test_core.py                   # Pengujian unit lokal (non-API) untuk core.py
```

*(File `.env` dan folder `.venv/` dibuat secara lokal di komputer masing-masing dan tidak dimasukkan ke Git.)*

---

## Prasyarat Instalasi

1. **Python 3.10 atau lebih baru** terpasang dan tersedia di terminal (`python --version`).
2. **Git** terpasang untuk mengelola dan menyinkronkan repository tim.
3. **API Key LLM** aktif dari provider yang mendukung endpoint OpenAI-compatible Chat Completions (misalnya OpenAI, Groq, OpenRouter, atau endpoint kompatibel lainnya).

---

## Panduan Cepat Setelah `git clone` (Untuk Anggota Kelompok)

Supaya aman, file `.env` (API key) dan `.venv/` **tidak** diunggah ke GitHub. Setelah melakukan `git clone`, gunakan peluncur otomatis **`mulai.py`** agar tidak perlu menyiapkan `.venv` dan `pip install` secara manual:

Ganti placeholder URL dan nama folder berikut dengan informasi repository Kelompok 4:

```bash
git clone https://github.com/cica03/Rekap-Laporan-Organisasi.git
cd Ekstraksi.AI
python mulai.py
```

Saat dijalankan pertama kali, `mulai.py` otomatis membuat `.venv`, menginstal `requirements.txt`, dan menyalin `.env.example` menjadi `.env`. Anda tinggal mengisi `LLM_API_KEY` di file `.env` lokal lalu jalankan ulang `python mulai.py`.

<details>
<summary>Atau langkah manual satu per satu (PowerShell / Git Bash)</summary>

### Windows PowerShell
```powershell
git clone <URL_REPOSITORY_KELOMPOK_4>
cd <FOLDER_REPOSITORY>
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```
*(Jika PowerShell memblokir aktivasi `.venv`, jalankan `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` sekali terlebih dahulu.)*

### Git Bash
```bash
git clone <URL_REPOSITORY_KELOMPOK_4>
cd <FOLDER_REPOSITORY>
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
cp .env.example .env
```

</details>

### Isi `.env` Lokal Sebelum Menjalankan Program
Buka file `.env` yang baru dibuat, lalu isi `LLM_API_KEY` menggunakan provider API yang dipilih kelompok. Jangan membagikan key melalui GitHub atau tangkapan layar. Sesuaikan nilai berikut dengan konfigurasi provider:

```env
LLM_API_KEY=isi_api_key_anda
LLM_BASE_URL=https://api.openai.com/v1
LLM_MODEL=gpt-4o-mini
LLM_TIMEOUT_SECONDS=30
LLM_USE_JSON_MODE=false
```

Setelah `.env` disimpan, langsung jalankan:
```bash
python mulai.py
```
*(Atau dengan `.venv` aktif: `python -m unittest discover -s tests -v` dan `python core.py`.)*

---

## Cara Clone Repository

Ganti placeholder dengan URL dan nama folder repository tim:

```bash
git clone <URL_REPOSITORY_KELOMPOK_4>
cd <FOLDER_REPOSITORY>
```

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

### Cara Memasukkan Laporan Multi-Baris di Terminal
1. Ketik atau tempel (*paste*) laporan kegiatan organisasi/UKM di terminal.
2. Untuk mengakhiri input dan mulai memproses:
   - Tekan **Enter** pada baris kosong setelah baris terakhir laporan, **atau**
   - Ketik `END` pada baris baru lalu tekan **Enter**, **atau**
   - Tekan tombol EOF (`Ctrl+Z` lalu `Enter` di Windows, atau `Ctrl+D` di Linux/macOS).
3. Program akan mengirim laporan ke API LLM dan menampilkan hasil JSON yang sudah divalidasi dengan `json.dumps(..., ensure_ascii=False, indent=2)`.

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
> - Selalu jalankan `git status` sebelum `git commit` untuk memastikan hanya file aman yang 