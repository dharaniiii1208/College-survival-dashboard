import streamlit as st
import json
import os

# 1. Data Management Functions
def load_data():
    if os.path.exists('attendance_data.json'):
        with open('attendance_data.json', 'r') as f:
            return json.load(f)
    return {}

def save_data(data):
    with open('attendance_data.json', 'w') as f:
        json.dump(data, f)

# 2. UI Setup
st.set_page_config(page_title="College Survival Dashboard", page_icon="🛡️")
st.title("🛡️ Attendance Tracker")

data = load_data()

# 3. Sidebar: Manage Subjects
with st.sidebar:
    st.header("Subject Settings")
    new_sub = st.text_input("New Subject Name")
    if st.button("Add Subject") and new_sub:
        if new_sub not in data:
            data[new_sub] = {"attended": 0, "total": 0}
            save_data(data)
            st.rerun()

# 4. Main Dashboard
if not data:
    st.info("Start by adding a subject in the sidebar (e.g., Data Structures).")
else:
    selected_sub = st.selectbox("Select Subject to Update", list(data.keys()))
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button(f"➕ Log Attendance for {selected_sub}"):
            data[selected_sub]["attended"] += 1
            data[selected_sub]["total"] += 1
            save_data(data)
            st.rerun()
            
    with col2:
        if st.button(f"❌ Log Absence for {selected_sub}"):
            data[selected_sub]["total"] += 1
            save_data(data)
            st.rerun()

    # Calculation logic
    att = data[selected_sub]["attended"]
    tot = data[selected_sub]["total"]
    
    if tot > 0:
        perc = (att / tot) * 100
        st.metric(f"{selected_sub} Progress", f"{perc:.1f}%")
        st.progress(perc / 100)
    else:
        st.write("No classes logged yet.")