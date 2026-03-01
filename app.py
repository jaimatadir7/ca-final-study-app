import streamlit as st
import json
import pdfplumber
import re
import os
from openai import OpenAI

# ---------------- BASIC SETUP ----------------
st.set_page_config(page_title="CA Final AI", layout="centered")

st.title("📚 CA Final Personal AI")
st.subheader("Only for Study | Only for CA Final")

client = OpenAI()

# ---------------- SUBJECT SELECTION ----------------
subject = st.selectbox(
    "Select Subject",
    ["FR", "AFM", "DT", "IDT", "AUDIT"]
)

# ---------------- LOAD SYLLABUS ----------------
syllabus_file = f"syllabus/{subject}.json"

if not os.path.exists(syllabus_file):
    st.error(f"Syllabus file not found for {subject}")
    st.stop()

with open(syllabus_file, "r", encoding="utf-8") as f:
    syllabus_data = json.load(f)

chapters = syllabus_data["chapters"]

st.markdown(f"## 📘 {subject} – Chapter List")
for ch in chapters:
    st.write(f"Chapter {ch['chapter_no']} – {ch['chapter_name']}")

st.markdown("---")

# ---------------- PDF UPLOAD ----------------
st.markdown("## 📄 Upload Question PDF")
uploaded_pdf = st.file_uploader("Upload CA Final Question PDF", type=["pdf"])

if uploaded_pdf:
    extracted_text = ""

    with pdfplumber.open(uploaded_pdf) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                extracted_text += text + "\n"

    st.success("PDF text extracted successfully")

    questions = re.split(
        r'\n\s*(?:Question|Q\.?|Q\d+|\d+\.)\s*',
        extracted_text
    )

    st.markdown("## 🧠 Question → Chapter Mapping (Preview)")

    q_no = 1
    for q in questions:
        if len(q.strip()) < 60:
            continue

        st.markdown(f"### Question {q_no}")
        st.write(q[:500] + "...")
        st.markdown("---")

        q_no += 1

# ---------------- GPT TEST ----------------
st.markdown("---")
st.markdown("## 🤖 ChatGPT Test")

if st.button("Test ChatGPT"):
    response = client.responses.create(
        model="gpt-4.1-mini",
        input="Audit planning kya hota hai?"
    )

    st.success("ChatGPT ka reply:")
    st.write(response.output_text)