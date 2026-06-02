# 🤖 Question Generator 🚀

Ever wanted to create your own super-powered quiz? This app lets you pick a subject and a topic, and then it generates questions for you!

---

## 📖 Project Overview
This is a simple web application built with **FastAPI**.  
It allows users to:
- Select a subject (e.g., Mathematics, Science, History).
- Enter a specific topic (e.g., Quadratic Equations, Space Exploration).
- Choose how many questions they want.  

The app then displays a styled list of questions directly in the browser.

---

## 🛠️ Steps / Approach
1. **Backend (main.py)**  
   - Built with FastAPI.  
   - Defines routes for the homepage (`/`) and question generation (`/generate`).  
   - Uses `Form(...)` to collect user input.  
   - Generates sample questions dynamically and injects them into the HTML template.

2. **Frontend (static/index.html)**  
   - Contains a form with subject dropdown, topic input, and number of questions.  
   - Includes a placeholder (`<!--RESULTS-->`) where generated questions are displayed.

3. **Styling (static/style.css)**  
   - Provides a clean, responsive design.  
   - Styled form, buttons, and results section for better user experience.

4. **Static Files**  
   - Mounted with FastAPI’s `StaticFiles` so CSS and HTML load correctly.

---

## 🚀 Quick Start
1. **Activate your environment**:
   - Linux/Mac: `source .venv/bin/activate`
   - Windows: `.venv\Scripts\activate`
2. **Install dependencies**:
   ```bash
   pip install fastapi uvicorn python-multipart requests
