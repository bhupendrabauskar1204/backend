import ollama
from docx import Document


def generate_updated_resume(resume_text, job_description, missing_skills):

    prompt = f"""
Improve the following resume to better match the job description.

Job Description:
{job_description}

Resume:
{resume_text}

Missing Skills:
{missing_skills}

Return an improved resume with the same structure.
"""

    response = ollama.chat(
        model="tinyllama",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response["message"]["content"]


def save_updated_resume(text, output_path):

    doc = Document()

    for line in text.split("\n"):
        doc.add_paragraph(line)

    doc.save(output_path)