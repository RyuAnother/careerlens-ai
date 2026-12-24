import hashlib
from html import escape
from pathlib import Path
import streamlit as st
import config
from services import ai_service, pdf_service, report_service
from utils.helpers import score

st.set_page_config(page_title=config.APP_NAME, page_icon="🔎", layout="centered")
css = (Path(__file__).parent / "assets" / "style.css").read_text()
st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
st.title(config.APP_NAME)
st.caption("Intelligent CV & Job Matching Assistant")

demo = st.radio("Mode", ["Demo (lokal)", "Gemini AI"], horizontal=True,
                index=1 if config.api_key() else 0) == "Demo (lokal)"
upload = st.file_uploader(f"CV (PDF, maks. {config.MAX_MB} MB)", type=["pdf"])
job = st.text_area("Deskripsi pekerjaan", height=200, max_chars=config.MAX_JOB_CHARS,
                   placeholder="Tempel persyaratan wajib dan nilai tambah di sini")
consent = True
if demo:
    st.info("Mode Demo memakai pencocokan kata kunci. Tidak ada data yang dikirim ke Google.")
else:
    st.warning("Teks CV dan lowongan akan dikirim ke Google Gemini. Email, tautan, dan nomor HP disamarkan "
               "secara otomatis, tetapi nama atau alamat bisa tetap terkirim. Pada free tier, Google dapat "
               "memakai dan meninjau data. Hapus informasi sensitif terlebih dahulu.")
    consent = st.checkbox("Saya paham dan setuju")

data = upload.getvalue() if upload else b""
current = hashlib.sha256(data + job.encode() + str(demo).encode()).hexdigest()

if st.button("Analisis kecocokan", type="primary", use_container_width=True):
    st.session_state.pop("result", None)
    if not upload:
        st.error("Unggah CV PDF terlebih dahulu.")
    elif len(job.strip()) < config.MIN_JOB_CHARS:
        st.error(f"Deskripsi pekerjaan minimal {config.MIN_JOB_CHARS} karakter.")
    elif not consent:
        st.error("Centang persetujuan pengiriman data.")
    else:
        try:
            with st.spinner("Menganalisis CV..."):
                cv = pdf_service.extract_text(data)
                run = ai_service.analyze_demo if demo else ai_service.analyze_gemini
                st.session_state.result = (current, run(cv, job), "Demo" if demo else "Gemini AI")
        except (pdf_service.PDFError, ai_service.AIError) as exc:
            st.error(str(exc))

saved = st.session_state.get("result")
if saved and saved[0] == current:
    _, result, mode = saved
    value = score(result.requirements)
    st.markdown(f'<div class="ring" style="--p:{value}"><span>{value}%</span></div>'
                f'<p class="center">Estimasi kecocokan ({mode})</p>', unsafe_allow_html=True)
    st.write(result.summary)
    st.caption(report_service.DISCLAIMER + " Skor: wajib bobot 2, tambahan 1, sebagian setengah.")
    for flag, name in [(True, "Skill wajib"), (False, "Skill tambahan")]:
        group = [r for r in result.requirements if r.required == flag]
        if group:
            met = sum(r.status == "ada" for r in group)
            st.progress(met / len(group), text=f"{name}: {met} dari {len(group)} ditemukan")
    skills, advice = st.tabs(["Analisis skill", "Rekomendasi"])
    with skills:
        for r in result.requirements:
            st.markdown(f'<div class="card {r.status}"><b>{escape(r.skill)}</b> · '
                        f'{report_service.LABEL[r.status]}<br>{escape(r.reason)}<br>'
                        f'<small>{escape(r.evidence)}</small></div>', unsafe_allow_html=True)
    with advice:
        for title, tips in [("Perbaikan CV", result.cv_tips), ("Skill untuk dipelajari", result.learning),
                            ("Deskripsi pengalaman", result.experience_tips)]:
            st.subheader(title)
            for tip in tips:
                st.text("• " + tip)
        if result.rewrites:
            st.subheader("Contoh perbaikan kalimat")
            for w in result.rewrites:
                st.text(f"Asli: {w.original}\nSaran: {w.improved}")
    st.download_button("Unduh laporan PDF", report_service.build_pdf(result, value, mode),
                       "careerlens-report.pdf", "application/pdf", use_container_width=True)

st.divider()
st.caption(f"Developer: {config.DEVELOPER}. CV diproses di memori dan tidak disimpan oleh aplikasi.")
