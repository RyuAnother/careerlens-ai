import io
from datetime import date
from html import escape
import pymupdf as fitz
import config

LABEL = {"ada": "Ditemukan", "sebagian": "Sebagian", "tidak_ditemukan": "Tidak ditemukan"}
DISCLAIMER = ("Estimasi ini bukan penilaian objektif dan bukan jaminan diterima kerja. "
              "Verifikasi setiap saran sebelum dipakai.")

def build_pdf(a, score: int, mode: str) -> bytes:
    items = lambda xs: "<ul>" + "".join(f"<li>{escape(x)}</li>" for x in xs) + "</ul>"
    html = (f"<h1>{config.APP_NAME}</h1><p>Laporan {date.today():%d-%m-%Y} | Mode: {escape(mode)}</p>"
            f"<h2>Estimasi kecocokan: {score}%</h2><p>{escape(a.summary)}</p><h2>Persyaratan</h2>")
    for r in a.requirements:
        html += (f"<p><b>{escape(r.skill)}</b> ({'wajib' if r.required else 'tambahan'}): {LABEL[r.status]}<br>"
                 f"{escape(r.reason)}" + (f"<br><i>Bukti: {escape(r.evidence)}</i>" if r.evidence else "") + "</p>")
    for title, xs in [("Perbaikan CV", a.cv_tips), ("Skill untuk dipelajari", a.learning),
                      ("Deskripsi pengalaman", a.experience_tips),
                      ("Contoh kalimat", [f"{w.original} -> {w.improved}" for w in a.rewrites])]:
        if xs:
            html += f"<h2>{title}</h2>{items(xs)}"
    html += f"<p><i>{DISCLAIMER}</i></p><p>Developer: {config.DEVELOPER}</p>"
    out = io.BytesIO()
    writer = fitz.DocumentWriter(out)
    story = fitz.Story(html, user_css="body{font-family:sans-serif;font-size:10pt} h1,h2{color:#0b1f3a}")
    page = fitz.paper_rect("a4")
    more = 1
    while more:
        device = writer.begin_page(page)
        more, _ = story.place(page + (48, 48, -48, -48))
        story.draw(device)
        writer.end_page()
    writer.close()
    return out.getvalue()
