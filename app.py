import streamlit as st
import sqlite3

st.set_page_config(page_title="Student Management System")

st.title("🎓 Student Management System")
st.write("Manage Student Records Easily")

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    department TEXT,
    email TEXT
)
""")
conn.commit()

menu = st.sidebar.selectbox(
    "Select Option",
    ["Add Student", "View Students", "Search Student", "Delete Student"]
)

if menu == "Add Student":
    st.header("Add Student")
    name = st.text_input("Name")
    age = st.number_input("Age", min_value=1, max_value=100)
    department = st.text_input("Department")
    email = st.text_input("Email")

    if st.button("Add Student"):
        cursor.execute(
            "INSERT INTO students (name, age, department, email) VALUES (?, ?, ?, ?)",
            (name, age, department, email)
        )
        conn.commit()
        st.success("Student Added Successfully!")

elif menu == "View Students":
    st.header("All Students")
    cursor.execute("SELECT * FROM students")
    st.dataframe(cursor.fetchall())

elif menu == "Search Student":
    st.header("Search Student")
    sid = st.number_input("Enter Student ID", min_value=1, step=1)
    if st.button("Search"):
        cursor.execute("SELECT * FROM students WHERE id=?", (sid,))
        result = cursor.fetchall()
        st.dataframe(result)

elif menu == "Delete Student":
    st.header("Delete Student")
    sid = st.number_input("Enter Student ID", min_value=1, step=1)
    if st.button("Delete"):
        cursor.execute("DELETE FROM students WHERE id=?", (sid,))
        conn.commit()
        st.success("Student Deleted Successfully!")

conn.close()
