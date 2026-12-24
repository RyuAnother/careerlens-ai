import re

def redact(text: str) -> str:
    """Samarkan email, tautan, dan nomor telepon sebelum dikirim ke AI."""
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.-]+", "[EMAIL]", text)
    text = re.sub(r"(https?://|www\.|linkedin\.com/)\S+", "[TAUTAN]", text)
    return re.sub(r"(?<!\w)(?:\+62|62|0)[\s-]?8(?:[\s-]?\d){7,11}(?!\d)", "[TELEPON]", text)

def normalize(text: str) -> str:
    return " ".join(text.lower().split())

def has_term(text: str, term: str) -> bool:
    return re.search(rf"(?<!\w){re.escape(term.lower())}(?!\w)", text.lower()) is not None

def score(requirements) -> int:
    """Skor transparan: wajib bobot 2, tambahan 1; sebagian bernilai setengah."""
    value = {"ada": 1.0, "sebagian": 0.5, "tidak_ditemukan": 0.0}
    total = sum(2 if r.required else 1 for r in requirements)
    got = sum((2 if r.required else 1) * value[r.status] for r in requirements)
    return round(100 * got / total) if total else 0
