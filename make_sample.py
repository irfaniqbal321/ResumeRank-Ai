from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.pyplot as plt

resumes = {
    "Ali_Raza.pdf": """Ali Raza
Python Developer
Experience: 3 years
Skills: Python, Django, REST API, Streamlit, Gemini AI, PyPDF2, SQL
Projects: Built AI resume screening tool, E-commerce API with Django
Education: BS Computer Science""",
    "Ahmed_Khan.pdf": """Ahmed Khan
Data Entry Operator
Experience: 1 year
Skills: MS Word, Excel, Typing, Data Entry
Projects: School records entry
Education: Intermediate"""
}

for filename, text in resumes.items():
    with PdfPages(filename) as pdf:
        fig = plt.figure(figsize=(8.27, 11.69))
        fig.text(0.1, 0.9, text, va="top", fontsize=12, family="monospace")
        plt.axis("off")
        pdf.savefig(fig)
        plt.close()
    print(filename, "ban gaya")