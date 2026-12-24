import pymupdf as fitz
import pytest
from services import ai_service, pdf_service, report_service
from utils.helpers import redact, score

CV = "Pengalaman\nMembuat skrip Python untuk laporan.\nMenggunakan Git untuk proyek pribadi.\nKontak: a@b.com 081234567890"
JOB = "Persyaratan wajib: Python, SQL\nNilai tambah: Git"

def test_flow():
    doc = fitz.open()
    doc.new_page().insert_text((50, 50), CV)
    result = ai_service.analyze_demo(pdf_service.extract_text(doc.tobytes()), JOB)
    assert score(result.requirements) == 60
    assert report_service.build_pdf(result, 60, "Demo").startswith(b"%PDF")

def test_guards():
    with pytest.raises(pdf_service.PDFError):
        pdf_service.extract_text(b"bukan pdf")
    assert "a@b.com" not in redact(CV) and "081234567890" not in redact(CV)
    result = ai_service.analyze_demo(CV, JOB)
    result.requirements[0].evidence = "Ahli Python 10 tahun"
    assert ai_service.verify(result, CV).requirements[0].status == "tidak_ditemukan"


def test_api_key_without_secrets(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    assert isinstance(__import__("config").api_key(), str)
