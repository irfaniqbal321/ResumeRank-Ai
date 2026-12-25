import streamlit as st
import PyPDF2
import smtplib
from email.mime.text import MIMEText
import google.generativeai as genai
import json

# API key Streamlit Secrets se aayegi, code mein nahi likhi
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
model = genai.GenerativeModel("models/gemini-3.5-flash-lite")

st.title("ResumeRank AI")
st.write("AI Agent jo resumes screen karke HR ko email karta hai")

job = st.text_area("Job Requirement likho", height=150,
    placeholder="Example: Python Developer, 2 saal experience, Django, REST API...")

resumes = st.file_uploader("Resumes upload karo (PDF)",
    type="pdf", accept_multiple_files=True)

hr_email = st.text_input("HR ki Email")

def pdf_text(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

def screen_resume(job, resume_text):
    prompt = f"""
    Tum ek HR recruiter ho.
    Job Requirement: {job}
    Candidate Resume: {resume_text[:4000]}

    Sirf JSON mein jawab do:
    {{"name": "candidate ka naam", "score": 0,
      "skills_match": ["skill1", "skill2"],
      "reason": "ek line mein wajah"}}
    """
    result = model.generate_content(prompt)
    clean = result.text.replace("```json", "").replace("```", "").strip()
    return json.loads(clean, strict=False)

def send_email(to_email, report):
    msg = MIMEText(report)
    msg["Subject"] = "ResumeRank AI - Ranked Candidates"
    msg["From"] = st.secrets["EMAIL"]
    msg["To"] = to_email
    server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
    server.login(st.secrets["EMAIL"], st.secrets["APP_PASSWORD"])
    server.send_message(msg)
    server.quit()

if st.button("Screen Resumes"):
    if not job or not resumes:
        st.warning("Pehle job requirement aur resumes daalo")
    else:
        results = []
        for r in resumes:
            with st.spinner(f"{r.name} check ho raha hai..."):
                data = screen_resume(job, pdf_text(r))
                data["score"] = int(data["score"])
                data["file"] = r.name
                results.append(data)

        results = sorted(results, key=lambda x: x["score"], reverse=True)

        report = f"Job: {job}\n\nRanked Candidates:\n\n"
        for i, c in enumerate(results, 1):
            st.write(f"**#{i} {c['name']} - {c['score']}/100**")
            st.write(c["reason"])
            report += f"#{i} {c['name']} | Score: {c['score']}/100 | {c['reason']}\n"

        if hr_email:
            send_email(hr_email, report)
            st.success(f"Report HR ko email kar di: {hr_email}")