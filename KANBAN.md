# Papan Kanban Sprint 1 — Kelompok 4 (MK230)

Dokumen ini mencatat status aktual **10 kartu kerja Sprint 1** sesuai kolom wajib pada lembar kerja: **Backlog**, **To Do**, **In Progress**, **Review**, dan **Done**.

> **Aturan Status Jujur:** Kartu hanya dipindahkan ke **Done** setelah bukti teknis nyata (eksekusi lokal, unit test, dan/atau output API aktual) benar-benar dijalankan dan diperiksa.

---

## Ringkasan Papan Kanban

### Backlog
- *(Kosong — seluruh 10 kartu Sprint 1 sudah masuk antrean kerja aktif)*

### To Do
- **Kartu 10:** Review DoD dan persiapan demo *(alur demo 3–5 menit sudah disiapkan di `PANDUAN_PENGISIAN_LEMBAR_KERJA.md`; tinggal melengkapi identitas anggota, screenshot final, dan mengisi PDF resmi)*

### In Progress
- **Kartu 1:** Repository tim dan akses anggota *(pastikan repository yang digunakan adalah milik Kelompok 4 dan seluruh anggota dapat melakukan `git clone`/`git pull`)*
- **Kartu 4:** Keamanan kredensial *(`.env` lokal aman tanpa tercetak di output dan tidak di-commit; pastikan tampilan repo GitHub bersih tanpa `.env` serta screenshot bebas rahasia)*

### Review
- **Kartu 3:** `.gitignore` dan `.env.example` *(file sudah dibuat tanpa API key asli dan ter-push ke `main`; tinggal konfirmasi `git status --ignored` oleh tim)*
- **Kartu 6:** `SYSTEM_PROMPT` sesuai proposal *(`SYSTEM_PROMPT` sudah disesuaikan dengan skema Kelompok 4; cocokkan dengan proposal tim bila tersedia)*
- **Kartu 9:** `README.md` dan tiga kasus pengujian *(dokumentasi dan skenario U1–U3 sudah disesuaikan dengan laporan kegiatan organisasi/UKM; pengujian ulang API nyata untuk konteks Kelompok 4 masih diperlukan)*

### Done
- **Kartu 2:** Virtual environment dan dependensi *(`.venv` berisi `requests` dan `python-dotenv`; seluruh 17 unit test lulus pada lingkungan ini)*
- **Kartu 5:** Arsitektur dan kontrak fungsi `core.py` *(`core.py` menyediakan `rekap_laporan_kegiatan(laporan: str) -> dict[str, str]`; kontrak impor terverifikasi melalui unit test, uji CLI/API tetap perlu dilakukan)*
- **Kartu 7:** Integrasi API LLM nyata dan timeout *(integrasi API OpenAI-compatible dan penanganan timeout/error dipertahankan; uji end-to-end dengan laporan Kelompok 4 masih diperlukan)*
- **Kartu 8:** Parsing serta validasi JSON *(`json.loads()`, empat kunci wajib, dan tiga pilihan `status_kendala` terverifikasi melalui unit test)*

---

## Detail 10 Kartu Kerja Sprint 1

| No | Kartu Kerja | Penanggung Jawab | Status Saat Ini | Bukti Penyelesaian & Kekurangan yang Tersisa |
| --- | --- | --- | --- | --- |
| 1 | Repository tim dan akses anggota | Tim Kelompok 4 | **In Progress** | Pastikan tautan repository dan akses `git clone`/`git pull` seluruh anggota sesuai repository Kelompok 4. |
| 2 | Virtual environment dan dependensi | Tim Kelompok 4 | **Done** | `.venv` berisi `requests` dan `python-dotenv`; 17 unit test lulus pada lingkungan ini. |
| 3 | `.gitignore` dan `.env.example` | Tim Kelompok 4 | **Review** | Pastikan file template dan aturan ignore tersedia di repository Kelompok 4 serta tidak memuat API key asli. |
| 4 | Keamanan kredensial | Tim Kelompok 4 | **In Progress** | Pastikan `.env` lokal tidak masuk commit atau tangkapan layar pengumpulan. |
| 5 | Arsitektur dan kontrak fungsi `core.py` | Tim Kelompok 4 | **Done** | `core.py` terpisah dari UI, fungsi `rekap_laporan_kegiatan(laporan: str) -> dict[str, str]` tersedia; kontrak impor diuji, uji CLI/API masih diperlukan. |
| 6 | `SYSTEM_PROMPT` sesuai proposal | Tim Kelompok 4 | **Review** | Prompt menggunakan skema Kelompok 4 dan guardrails anti-karangan kendala/anggaran; cocokkan dengan proposal tim jika tersedia. |
| 7 | Integrasi API LLM nyata dan timeout | Tim Kelompok 4 | **Done** | Integrasi API OpenAI-compatible dengan `timeout` dan penanganan error dipertahankan; uji menggunakan laporan kegiatan Kelompok 4. |
| 8 | Parsing serta validasi JSON | Tim Kelompok 4 | **Done** | Parser memvalidasi tepat empat kunci wajib dan tiga pilihan `status_kendala`; seluruh 17 unit test lulus. |
| 9 | `README.md` dan tiga kasus pengujian | Tim Kelompok 4 | **Review** | README dan skenario U1–U3 sudah diarahkan ke konteks laporan kegiatan; catat hasil aktual setelah pengujian API. |
| 10 | Review DoD dan persiapan demo | Seluruh Anggota Kelompok 4 | **To Do** | Siapkan demo 3–5 menit, hasil tiga kasus uji, dan bukti DoD sesuai lembar kerja Sprint 1. |
