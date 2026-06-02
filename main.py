import json
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

def build_page(results_html=""):
    with open("static/index.html", encoding="utf-8") as file:
        html = file.read()
    # Replace placeholder with results
    html = html.replace("<!--RESULTS-->", results_html)
    return html

@app.get("/", response_class=HTMLResponse)
def home():
    return build_page()

@app.post("/generate")
def generate(subject: str = Form(...), topic: str = Form(...), num_questions: int = Form(...)):
    # For now, generate dummy questions (no external API)
    questions = [f"Sample {subject} question {i+1} on {topic}" for i in range(num_questions)]
    questions_html = "".join(f"<li>{q}</li>" for q in questions)

    result_html = f"""
    <div class="results">
        <h2>{subject} - {topic}</h2>
        <ol>{questions_html}</ol>
    </div>
    """
    return HTMLResponse(build_page(result_html))
