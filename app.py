import streamlit as st
import json
import os

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Student Management System",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@400;600;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Syne', sans-serif;
}

/* Background */
.stApp {
    background: #0d0d0d;
    color: #f0ece4;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #111111;
    border-right: 1px solid #2a2a2a;
}
section[data-testid="stSidebar"] .stRadio label {
    font-family: 'Space Mono', monospace;
    font-size: 0.85rem;
    color: #aaa;
    padding: 0.4rem 0;
}

/* Headings */
h1 { font-family: 'Syne', sans-serif; font-weight: 800; color: #f0ece4 !important; }
h2, h3 { font-family: 'Syne', sans-serif; font-weight: 600; color: #f0ece4 !important; }

/* Cards */
.card {
    background: #191919;
    border: 1px solid #2a2a2a;
    border-radius: 12px;
    padding: 1.4rem 1.6rem;
    margin-bottom: 0.8rem;
    transition: border-color 0.2s;
}
.card:hover { border-color: #e8c84a; }
.card-id {
    font-family: 'Space Mono', monospace;
    font-size: 0.72rem;
    color: #e8c84a;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 0.35rem;
}
.card-name { font-size: 1.15rem; font-weight: 600; color: #f0ece4; margin-bottom: 0.2rem; }
.card-meta { font-family: 'Space Mono', monospace; font-size: 0.78rem; color: #777; }

/* Stat boxes */
.stat-box {
    background: #191919;
    border: 1px solid #2a2a2a;
    border-radius: 10px;
    padding: 1.2rem;
    text-align: center;
}
.stat-number {
    font-family: 'Space Mono', monospace;
    font-size: 2.2rem;
    font-weight: 700;
    color: #e8c84a;
}
.stat-label { font-size: 0.8rem; color: #777; margin-top: 0.2rem; }

/* Accent button */
.stButton > button {
    background: #e8c84a !important;
    color: #0d0d0d !important;
    font-family: 'Space Mono', monospace !important;
    font-size: 0.82rem !important;
    font-weight: 700 !important;
    border: none !important;
    border-radius: 6px !important;
    padding: 0.55rem 1.4rem !important;
    letter-spacing: 0.06em !important;
    transition: opacity 0.2s !important;
}
.stButton > button:hover { opacity: 0.85 !important; }

/* Inputs */
.stTextInput > div > div > input,
.stNumberInput > div > div > input,
.stSelectbox > div > div {
    background: #191919 !important;
    color: #f0ece4 !important;
    border: 1px solid #2a2a2a !important;
    border-radius: 6px !important;
    font-family: 'Space Mono', monospace !important;
    font-size: 0.85rem !important;
}
.stTextInput > div > div > input:focus,
.stNumberInput > div > div > input:focus {
    border-color: #e8c84a !important;
    box-shadow: 0 0 0 2px rgba(232,200,74,0.15) !important;
}

/* Labels */
label { color: #aaa !important; font-size: 0.82rem !important; font-family: 'Space Mono', monospace !important; }

/* Success / error / info */
.stSuccess { background: #0f2a18 !important; color: #4ade80 !important; border: 1px solid #16532d !important; }
.stError   { background: #2a0f0f !important; color: #f87171 !important; border: 1px solid #7f1d1d !important; }
.stInfo    { background: #111827 !important; color: #93c5fd !important; border: 1px solid #1e3a5f !important; }
.stWarning { background: #1c1700 !important; color: #fde68a !important; border: 1px solid #713f12 !important; }

/* Divider */
hr { border-color: #2a2a2a !important; }

/* Sidebar nav title */
.nav-title {
    font-family: 'Space Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.18em;
    color: #555;
    text-transform: uppercase;
    margin-bottom: 0.5rem;
}
</style>
""", unsafe_allow_html=True)

# ── Storage helpers ───────────────────────────────────────────────────────────
STORAGE_FILE = "storage.json"

def load_data():
    try:
        with open(STORAGE_FILE, "r") as f:
            data = json.load(f)
            # JSON keys are strings; convert student IDs to int
            raw = data.get("student", {})
            students = {int(k): v for k, v in raw.items()}
            code_id = data.get("code_id", 1)
            return students, code_id
    except FileNotFoundError:
        return {}, 1

def save_data(students, code_id):
    with open(STORAGE_FILE, "w") as f:
        json.dump({"student": students, "code_id": code_id}, f, indent=2)

# ── Session state init ────────────────────────────────────────────────────────
if "students" not in st.session_state:
    st.session_state.students, st.session_state.code_id = load_data()

def students(): return st.session_state.students
def next_id():  return st.session_state.code_id

def persist():
    save_data(st.session_state.students, st.session_state.code_id)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🎓 SMS")
    st.markdown("<div class='nav-title'>Navigation</div>", unsafe_allow_html=True)
    page = st.radio(
        "",
        ["📊 Dashboard", "➕ Add Student", "🔍 Search Student",
         "✏️ Update Student", "🗑️ Remove Student"],
        label_visibility="collapsed",
    )
    st.markdown("---")
    total = len(students())
    st.markdown(f"<div class='stat-box'><div class='stat-number'>{total}</div><div class='stat-label'>Total Students</div></div>", unsafe_allow_html=True)

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("# Student Management System")
st.markdown("<p style='color:#666;font-family:Space Mono,monospace;font-size:0.8rem;margin-top:-0.8rem;'>Built with Python · JSON · Streamlit</p>", unsafe_allow_html=True)
st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════════
# PAGE: DASHBOARD
# ══════════════════════════════════════════════════════════════════════════════
if page == "📊 Dashboard":
    st.markdown("## All Students")

    data = students()

    if not data:
        st.info("No students enrolled yet. Use **Add Student** to get started.")
    else:
        # Quick stats
        courses = [v["course"] for v in data.values()]
        unique_courses = len(set(courses))
        ages = [v["age"] for v in data.values()]
        avg_age = round(sum(ages) / len(ages), 1) if ages else 0

        c1, c2, c3 = st.columns(3)
        c1.markdown(f"<div class='stat-box'><div class='stat-number'>{len(data)}</div><div class='stat-label'>Enrolled Students</div></div>", unsafe_allow_html=True)
        c2.markdown(f"<div class='stat-box'><div class='stat-number'>{unique_courses}</div><div class='stat-label'>Unique Courses</div></div>", unsafe_allow_html=True)
        c3.markdown(f"<div class='stat-box'><div class='stat-number'>{avg_age}</div><div class='stat-label'>Average Age</div></div>", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Search / filter bar
        col_search, col_filter = st.columns([3, 1])
        with col_search:
            search_term = st.text_input("🔎 Filter by name or course", placeholder="e.g. Data Science")
        with col_filter:
            sort_by = st.selectbox("Sort by", ["ID", "Name", "Age", "Course"])

        # Apply filter & sort
        filtered = {k: v for k, v in data.items()
                    if search_term.lower() in v["name"].lower()
                    or search_term.lower() in v["course"].lower()}

        sort_map = {"ID": lambda x: x[0], "Name": lambda x: x[1]["name"],
                    "Age": lambda x: x[1]["age"], "Course": lambda x: x[1]["course"]}
        filtered = dict(sorted(filtered.items(), key=sort_map[sort_by]))

        st.markdown(f"<p style='color:#555;font-size:0.78rem;font-family:Space Mono,monospace;'>{len(filtered)} record(s)</p>", unsafe_allow_html=True)

        for sid, info in filtered.items():
            st.markdown(f"""
            <div class='card'>
                <div class='card-id'>Student ID · {sid}</div>
                <div class='card-name'>{info['name']}</div>
                <div class='card-meta'>Age: {info['age']} &nbsp;|&nbsp; Course: {info['course']}</div>
            </div>
            """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# PAGE: ADD STUDENT
# ══════════════════════════════════════════════════════════════════════════════
elif page == "➕ Add Student":
    st.markdown("## Add New Student")

    with st.form("add_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Full Name", placeholder="e.g. Aryan Sharma")
            age  = st.number_input("Age", min_value=1, max_value=120, value=18)
        with col2:
            course = st.text_input("Course", placeholder="e.g. B.Tech CSE")

        submitted = st.form_submit_button("➕ Enroll Student")

    if submitted:
        if not name.strip() or not course.strip():
            st.error("Name and Course cannot be empty.")
        else:
            sid = next_id()
            st.session_state.students[sid] = {
                "name": name.strip(),
                "age": int(age),
                "course": course.strip(),
            }
            st.session_state.code_id += 1
            persist()
            st.success(f"✅ **{name}** enrolled successfully! Student ID: **{sid}**")

# ══════════════════════════════════════════════════════════════════════════════
# PAGE: SEARCH
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🔍 Search Student":
    st.markdown("## Search Student")

    sid = st.number_input("Enter Student ID", min_value=1, step=1, value=1)
    if st.button("🔍 Search"):
        data = students()
        if sid in data:
            info = data[sid]
            st.markdown(f"""
            <div class='card'>
                <div class='card-id'>Student ID · {sid}</div>
                <div class='card-name'>{info['name']}</div>
                <div class='card-meta'>Age: {info['age']} &nbsp;|&nbsp; Course: {info['course']}</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.warning(f"No student found with ID **{sid}**.")

# ══════════════════════════════════════════════════════════════════════════════
# PAGE: UPDATE
# ══════════════════════════════════════════════════════════════════════════════
elif page == "✏️ Update Student":
    st.markdown("## Update Student")

    data = students()
    if not data:
        st.info("No students to update.")
    else:
        sid = st.number_input("Enter Student ID to update", min_value=1, step=1, value=1)

        if sid in data:
            existing = data[sid]
            st.markdown(f"<p style='color:#666;font-family:Space Mono,monospace;font-size:0.78rem;'>Current: {existing['name']} · Age {existing['age']} · {existing['course']}</p>", unsafe_allow_html=True)

            with st.form("update_form"):
                col1, col2 = st.columns(2)
                with col1:
                    new_name = st.text_input("New Name", value=existing["name"])
                    new_age  = st.number_input("New Age", min_value=1, max_value=120, value=existing["age"])
                with col2:
                    new_course = st.text_input("New Course", value=existing["course"])

                submitted = st.form_submit_button("✏️ Update")

            if submitted:
                if not new_name.strip() or not new_course.strip():
                    st.error("Name and Course cannot be empty.")
                else:
                    st.session_state.students[sid] = {
                        "name": new_name.strip(),
                        "age": int(new_age),
                        "course": new_course.strip(),
                    }
                    persist()
                    st.success(f"✅ Student **{sid}** updated successfully!")
        else:
            st.warning(f"No student found with ID **{sid}**.")

# ══════════════════════════════════════════════════════════════════════════════
# PAGE: REMOVE
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🗑️ Remove Student":
    st.markdown("## Remove Student")

    data = students()
    if not data:
        st.info("No students to remove.")
    else:
        sid = st.number_input("Enter Student ID to remove", min_value=1, step=1, value=1)

        if sid in data:
            info = data[sid]
            st.markdown(f"""
            <div class='card'>
                <div class='card-id'>Student ID · {sid}</div>
                <div class='card-name'>{info['name']}</div>
                <div class='card-meta'>Age: {info['age']} &nbsp;|&nbsp; Course: {info['course']}</div>
            </div>
            """, unsafe_allow_html=True)
            st.warning("⚠️ This action is permanent and cannot be undone.")
            if st.button("🗑️ Confirm Remove"):
                del st.session_state.students[sid]
                persist()
                st.success(f"✅ Student **{sid}** removed successfully!")
                st.rerun()
        else:
            st.warning(f"No student found with ID **{sid}**.")