# 🎓 StudentBase — Student Management System

A production-style Student Management System built with **Python** and **Streamlit**, featuring a clean separation between UI and business logic.

---

## 📁 Project Structure

```
project/
├── your_original_code.py   # Core logic — add, remove, search, update students
├── storage.json            # Auto-generated data file (JSON database)
├── app.py                  # Streamlit UI — only takes input & shows output
└── README.md
```

> **The UI never handles logic. The logic never touches the UI.** Clean, production-style architecture.

---

## ✨ Features

- ➕ **Add Student** — Enroll a new student with name, age, and course
- 🔍 **Search Student** — Look up any student instantly by ID
- ✏️ **Update Record** — Edit an existing student's details
- 🗑️ **Remove Student** — Delete a record with confirmation step
- 📊 **Dashboard** — Live stats: total students, unique courses, average age

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/your-username/student-management-system.git
cd student-management-system
```

### 2. Install dependencies

```bash
pip install streamlit
```

### 3. Run the app

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501` in your browser.

---

## 🛠️ Tech Stack

| Layer    | Technology          |
|----------|---------------------|
| UI       | Streamlit           |
| Logic    | Python              |
| Storage  | JSON (storage.json) |

---

## 📸 Screenshots

> Add screenshots of your running app here after launching it.

---

## 🧠 How It Works

```
app.py  →  collects input from user
        →  calls functions from your_original_code.py
        →  displays the returned output
```

`app.py` only imports and calls these functions:

```python
from your_original_code import (
    add_student,
    remove_student,
    search_student,
    update_student,
    load_json,
    student,
)
```

No business logic lives in the UI. No UI code lives in the logic. ✅

---

## 👨‍💻 Author

**Your Name**
- GitHub: [@your-username](https://github.com/your-username)
- LinkedIn: [your-linkedin](https://linkedin.com/in/your-linkedin)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
