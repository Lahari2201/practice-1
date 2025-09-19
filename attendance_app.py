import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(page_title="Attendance System", page_icon="✅")

st.title("📋 Attendance System")

# Session state to store attendance data
if "attendance" not in st.session_state:
    st.session_state.attendance = pd.DataFrame(columns=["Name", "Status", "Date"])

# Sidebar: add student
st.sidebar.header("Add Student")
student_name = st.sidebar.text_input("Student Name")
if st.sidebar.button("Add Student"):
    if student_name and student_name not in st.session_state.attendance["Name"].values:
        st.session_state.attendance = pd.concat([
            st.session_state.attendance,
            pd.DataFrame({"Name": [student_name],
                          "Status": ["Not Marked"],
                          "Date": [date.today()]})
        ], ignore_index=True)
    else:
        st.sidebar.warning("Enter a unique student name")

st.subheader("Mark Attendance")

# Show table with radio buttons for each student
for i, row in st.session_state.attendance.iterrows():
    st.session_state.attendance.at[i, "Status"] = st.radio(
        f"{row['Name']}", 
        ["Present", "Absent", "Not Marked"], 
        index=["Present", "Absent", "Not Marked"].index(row["Status"]),
        horizontal=True,
        key=f"status_{i}"
    )
    st.session_state.attendance.at[i, "Date"] = date.today()

st.write("### Attendance Table")
st.dataframe(st.session_state.attendance)

# Download button
csv = st.session_state.attendance.to_csv(index=False).encode('utf-8')
st.download_button("Download Attendance CSV", data=csv, file_name=f"attendance_{date.today()}.csv", mime='text/csv')
