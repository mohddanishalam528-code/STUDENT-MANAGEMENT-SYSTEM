import streamlit as st
from main import (
    add_student,
    remove_student,
    search_student,
    display_student,
    update_student,
    load_json,
    student,
)

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="StudentBase",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Load data from JSON on startup ────────────────────────────────────────────
load_json()

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=DM+Sans:wght@400;500&display=swap');

html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
h1, h2, h3 { font-family: 'Syne', sans-serif !important; }

section[data-testid="stSidebar"] { background: #1a1a2e !important; }
section[data-testid="stSidebar"] * { color: #f0f0f0 !important; }

div[data-testid="metric-container"] {
    background: #1a1a2e;
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 14px;
    padding: 16px !important;
}
div[data-testid="metric-container"] label {
    color: #8892a4 !important;
    font-size: 12px !important;
    text-transform: uppercase;
    letter-spacing: 1px;
}
div[data-testid="metric-container"] div[data-testid="stMetricValue"] {
    font-family: 'Syne', sans-serif !important;
    font-size: 2rem !important;
    font-weight: 700 !important;
}
div.stButton > button {
    background: #e94560 !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 500 !important;
    padding: 8px 22px !important;
}
div.stButton > button:hover { background: #c73650 !important; }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
st.sidebar.markdown("""
<div style='padding:10px 0 20px;'>
  <div style='font-family:Syne,sans-serif;font-size:22px;font-weight:800;color:#f0f0f0;'>🎓 StudentBase</div>
  <div style='font-size:11px;color:#8892a4;letter-spacing:1px;text-transform:uppercase;margin-top:4px;'>Management Portal</div>
</div>
<hr style='border-color:rgba(255,255,255,0.08);margin-bottom:16px;'>
""", unsafe_allow_html=True)

page = st.sidebar.radio(
    "Navigation",
    ["📊 Dashboard", "➕ Add Student", "🔍 Search Student",
     "✏️ Update Record", "🗑️ Remove Student"],
    label_visibility="collapsed",
)

st.sidebar.markdown("""
<hr style='border-color:rgba(255,255,255,0.08);margin-top:20px;'>
<div style='display:flex;align-items:center;gap:10px;padding:8px 0;'>
  <div style='width:34px;height:34px;background:linear-gradient(135deg,#e94560,#7c3aed);
              border-radius:50%;display:flex;align-items:center;justify-content:center;
              font-weight:700;font-size:13px;color:#fff;'>AD</div>
  <div>
    <div style='font-size:13px;font-weight:500;color:#f0f0f0;'>Admin</div>
    <div style='font-size:11px;color:#8892a4;'>Super Admin</div>
  </div>
</div>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE: DASHBOARD
# ═══════════════════════════════════════════════════════════════════════════════
if page == "📊 Dashboard":
    st.markdown("## 📊 Dashboard")
    st.divider()

    total          = len(student)
    unique_courses = len(set(v["course"] for v in student.values())) if student else 0
    avg_age        = round(sum(v["age"] for v in student.values()) / total) if student else 0
    last_id        = max(student.keys()) if student else None

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("🎓 Total Students", total)
    c2.metric("📚 Unique Courses",  unique_courses)
    c3.metric("🎂 Average Age",     avg_age if total else "—")
    c4.metric("🪪 Last ID",         f"#{last_id}" if last_id else "—")

    st.markdown("### All Students")
    if student:
        rows = [{"ID": k, "Name": v["name"], "Age": v["age"], "Course": v["course"]}
                for k, v in student.items()]
        st.dataframe(rows, use_container_width=True, hide_index=True)
    else:
        st.info("No students enrolled yet.")


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE: ADD STUDENT  — calls your add_student()
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "➕ Add Student":
    st.markdown("## ➕ Add Student")
    st.divider()

    with st.form("add_form", clear_on_submit=True):
        name   = st.text_input("Full Name", placeholder="e.g. Rohan Sharma")
        col1, col2 = st.columns(2)
        age    = col1.number_input("Age", min_value=5, max_value=100, step=1, value=18)
        course = col2.text_input("Course", placeholder="e.g. Computer Science")
        submitted = st.form_submit_button("🎓 Enroll Student", use_container_width=True)

    if submitted:
        result = add_student(name, int(age), course)   # ← YOUR function
        st.success(f"✅ {result}")


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE: SEARCH STUDENT  — calls your search_student()
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "🔍 Search Student":
    st.markdown("## 🔍 Search Student")
    st.divider()

    sid = st.number_input("Student ID", min_value=1, step=1, value=1)

    if st.button("Search"):
        result = search_student(int(sid))              # ← YOUR function
        if "NOT FOUND" in result.upper():
            st.error(f"❌ {result}")
        else:
            st.success(f"✅ {result}")


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE: UPDATE RECORD  — calls your update_student()
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "✏️ Update Record":
    st.markdown("## ✏️ Update Record")
    st.divider()

    sid = st.number_input("Student ID to update", min_value=1, step=1, value=1)

    if st.button("📥 Load Student"):
        if int(sid) in student:
            st.session_state["upd_data"] = {"id": int(sid), **student[int(sid)]}
        else:
            st.error(f"❌ No student found with ID #{int(sid)}")

    if "upd_data" in st.session_state:
        s = st.session_state["upd_data"]
        st.markdown(f"**Editing ID #{s['id']}**")

        with st.form("update_form"):
            new_name   = st.text_input("Full Name", value=s["name"])
            col1, col2 = st.columns(2)
            new_age    = col1.number_input("Age", min_value=5, max_value=100, value=s["age"], step=1)
            new_course = col2.text_input("Course", value=s["course"])
            save_btn   = st.form_submit_button("💾 Save Changes", use_container_width=True)

        if save_btn:
            result = update_student(s["id"], new_name, int(new_age), new_course)  # ← YOUR function
            st.success(f"✅ {result}")
            del st.session_state["upd_data"]


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE: REMOVE STUDENT  — calls your remove_student()
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "🗑️ Remove Student":
    st.markdown("## 🗑️ Remove Student")
    st.divider()

    sid = st.number_input("Student ID", min_value=1, step=1, value=1)

    if st.button("🔍 Verify Student"):
        if int(sid) in student:
            st.session_state["rm_data"] = {"id": int(sid), **student[int(sid)]}
        else:
            st.error(f"❌ No student found with ID #{int(sid)}")

    if "rm_data" in st.session_state:
        s = st.session_state["rm_data"]
        st.warning(f"⚠️ Remove **{s['name']}** (ID #{s['id']}, {s['course']})? This cannot be undone.")

        col1, col2 = st.columns([1, 5])
        if col1.button("✅ Yes, Remove"):
            result = remove_student(s["id"])           # ← YOUR function
            st.success(f"✅ {result}")
            del st.session_state["rm_data"]
            st.rerun()
        if col2.button("❌ Cancel"):
            del st.session_state["rm_data"]
            st.rerun()