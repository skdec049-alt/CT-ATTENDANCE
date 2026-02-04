import streamlit as st
import pandas as pd
from datetime import date

# Load student data
FILE_NAME = 'CT ATTENDANCE.xlsx - Sheet1.csv'

def load_data():
    return pd.read_csv(FILE_NAME)

st.title("🎓 Student Attendance System")

df = load_data()
attendance_date = st.date_input("Select Date", date.today())

st.write(f"Marking attendance for: **{attendance_date}**")

# Create a list to store attendance status
attendance_status = []

# Create the interface
st.write("---")
for index, row in df.iterrows():
    col1, col2 = st.columns([1, 3])
    with col1:
        # Checkbox for each student
        is_present = st.checkbox(f"Present", key=f"student_{index}")
        attendance_status.append("Present" if is_present else "Absent")
    with col2:
        st.write(f"{row['Sl. No']}. {row['Student Name']}")

# Save Button
if st.button("Save Attendance"):
    # Add a new column for the selected date
    df[str(attendance_date)] = attendance_status
    
    # Save to a new file to avoid overwriting original data
    output_file = f"Attendance_{attendance_date}.csv"
    df.to_csv(output_file, index=False)
    
    st.success(f"Attendance saved successfully to {output_file}!")
    st.dataframe(df[[ 'Student Name', str(attendance_date)]])
