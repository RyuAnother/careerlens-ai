import pymupdf as fitz
import config

class PDFError(Exception):
    pass

def extract_text(data: bytes) -> str:
    """Baca PDF dari memori; tidak pernah ditulis ke disk."""
    if len(data) > config.MAX_MB * 1024 * 1024:
        raise PDFError(f"Ukuran file melebihi {config.MAX_MB} MB.")
    if not data.startswith(b"%PDF"):
        raise PDFError("File bukan PDF yang valid.")
    try:
        with fitz.open(stream=data, filetype="pdf") as doc:
            if doc.needs_pass:
                raise PDFError("PDF terkunci kata sandi. Unggah versi tanpa sandi.")
            if doc.page_count > config.MAX_PAGES:
                raise PDFError(f"Maksimal {config.MAX_PAGES} halaman.")
            text = "\n".join(page.get_text() for page in doc).strip()
    except PDFError:
        raise
    except Exception as exc:
        raise PDFError("PDF rusak atau tidak dapat dibaca.") from exc
    if len(text) < 100:
        raise PDFError("Teks hampir kosong (kemungkinan hasil scan). Gunakan PDF berbasis teks.")
    if len(text) > config.MAX_CV_CHARS:
        raise PDFError("Teks CV terlalu panjang. Ringkas CV Anda.")
    return text
