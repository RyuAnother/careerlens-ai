# CareerLens AI
Intelligent CV & Job Matching Assistant. Developer: **RIZKI YUDHARAGA**

## Fitur
- Unggah CV PDF (maks. 5 MB, 10 halaman) dengan validasi.
- Pemisahan skill wajib dan tambahan, bukti dari CV, dan skor yang transparan.
- Rekomendasi CV, skill, pengalaman, dan penulisan ulang kalimat (mode Gemini).
- Laporan PDF, serta Mode Demo tanpa API key.

## Screenshot
_Placeholder: tambahkan `docs/dashboard.png`, lalu `![Dashboard](docs/dashboard.png)`. Gunakan CV fiktif._

## Menjalankan (Android, lewat GitHub Codespaces)
Buka repo di browser, pilih **Code > Codespaces > Create codespace**, lalu di terminal:

    pip install -r requirements.txt
    streamlit run app.py

Buka port 8501 dari tab **Ports**. Di komputer atau Python lokal, perintahnya sama.

## API key
1. Buat API key melalui https://aistudio.google.com/apikey.
2. Untuk penggunaan lokal, isi `GEMINI_API_KEY` di file `.env` (salin dari `.env.example`).
3. Untuk Streamlit Community Cloud, buka **App settings > Secrets** lalu isi:
   `GEMINI_API_KEY = "API_KEY_ANDA"`
4. Jangan pernah commit `.env` atau `secrets.toml`.

**Peringatan publikasi:** API key yang dipasang oleh pemilik aplikasi dipakai bersama oleh semua pengunjung. Untuk peluncuran publik awal, disarankan deploy tanpa API key (Mode Demo) sampai pembatasan penggunaan dan biaya AI direncanakan.

## Konfigurasi
| Variabel | Fungsi |
|---|---|
| `GEMINI_API_KEY` | Kunci Gemini; kosong berarti Mode Demo menjadi default |
| `GEMINI_MODEL` | Default `gemini-3.8-flash` |

Batas ukuran dan panjang teks ada di `config.py` (ukuran juga di `.streamlit/config.toml`).

## Arsitektur
    app.py (UI) -> pdf_service (ekstraksi) -> ai_service (Gemini/Demo + verifikasi)
                -> helpers (redaksi, skor) -> report_service (PDF)

## Pengujian
    pip install pytest
    python -m pytest

## Deploy
Di https://share.streamlit.io pilih repo ini dan `app.py`. Isi di **Secrets**: `GEMINI_API_KEY = "..."`.
Kunci di aplikasi publik memakai kuota Anda; kosongkan untuk demo publik yang aman.

## Privasi dan batasan
CV tidak disimpan oleh aplikasi. Mode Gemini mengirim teks ke Google (email, tautan, dan nomor HP disamarkan; nama dan alamat mungkin tidak). Ketentuan data Google berlaku. PDF hasil scan belum didukung. Mode Demo hanya mengenali daftar skill terbatas. Hasil bukan jaminan diterima kerja.

## Roadmap
OCR, dukungan DOCX, UI bahasa Inggris, perbandingan beberapa lowongan, pembatasan pemakaian.
