# 🎓 Student Management System

A clean, full-featured **Student Management System** built with **Python** and **Streamlit** — featuring persistent JSON storage, CRUD operations, and a modern dark-themed dashboard UI.

---

## ✨ Features

| Feature | Description |
|---|---|
| ➕ Add Student | Enroll a new student with name, age, and course |
| 🔍 Search Student | Instantly look up any student by their unique ID |
| ✏️ Update Student | Edit existing student details in-place |
| 🗑️ Remove Student | Permanently delete a student record (with confirmation) |
| 📊 Dashboard | View all students with live stats, search & sort filters |
| 💾 Persistent Storage | All data saved to `storage.json` — survives app restarts |

---

## 🖥️ Tech Stack

- **Python 3.x**
- **Streamlit** — Interactive web UI
- **JSON** — Lightweight local data persistence

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/student-management-system.git
cd student-management-system
```

### 2. Install Dependencies

```bash
pip install streamlit
```

### 3. Run the App

```bash
streamlit run app.py
```

The app opens at `http://localhost:8501` in your browser.

---

## 📁 Project Structure

```
student-management-system/
│
├── app.py           # Streamlit UI — all pages & logic
├── storage.json     # Auto-generated — stores student data
└── README.md        # You're reading it!
```

> **Note:** `storage.json` is created automatically on first run. You can safely add it to `.gitignore` if you don't want to commit data.

---

## 📸 Screenshots

> *(Add screenshots here after running the app)*

| Dashboard | Add Student | Search |
|---|---|---|
| `screenshot_dashboard.png` | `screenshot_add.png` | `screenshot_search.png` |

---

## 🏗️ How It Works

1. **Session State** — Streamlit's `st.session_state` holds the student dict and ID counter in memory during a session.
2. **JSON Persistence** — Every add/update/remove operation writes to `storage.json`, so data is never lost on refresh.
3. **Auto-incrementing IDs** — Each new student gets a unique integer ID that never resets.

---

## 📋 Core Operations

```python
# Add
students[code_id] = {"name": ..., "age": ..., "course": ...}
code_id += 1

# Search
students[student_id]

# Update
students[student_id] = {"name": ..., "age": ..., "course": ...}

# Remove
del students[student_id]
```

---

## 🔮 Future Improvements

- [ ] Export student list to CSV / Excel
- [ ] Add photo upload per student
- [ ] Course-wise filtering & analytics charts
- [ ] Authentication (Admin login)
- [ ] Deploy on Streamlit Cloud

---

## 👤 Author

**MOHD DANISH ALAM**
- GitHub: [https://github.com/mohddanishalam528-code](https://github.com/mohddanishalam528-code)
- LinkedIn: [www.linkedin.com/in/mohd-danish-alam-5207b9243](www.linkedin.com/in/mohd-danish-alam-5207b9243)

---

## 📄 License

This project is open source under the [MIT License](LICENSE).

---

> ⭐ If you found this helpful, give it a star on GitHub!