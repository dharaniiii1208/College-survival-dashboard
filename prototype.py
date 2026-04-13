import streamlit as st
import pandas as pd

# Basic Page Configuration
st.set_page_config(page_title="College Survival Dashboard", layout="centered")

st.title("🛡️ College Survival Dashboard")
st.subheader("Attendance Tracker & Requirement Calculator")

# Sidebar for adding subjects
with st.sidebar:
    st.header("Manage Subjects")
    new_subject = st.text_input("Add a Subject (e.g., Data Structures)")
    if st.button("Add"):
        st.success(f"Added {new_subject}")

# App Logic: Attendance Calculation
st.info("Calculate your standing for a specific subject below.")

col1, col2 = st.columns(2)

with col1:
    attended = st.number_input("Classes Attended", min_value=0, value=0, step=1)
    total = st.number_input("Total Classes Held", min_value=0, value=0, step=1)

with col2:
    threshold = st.slider("Minimum % Required", 0, 100, 75)

if total > 0:
    current_perc = (attended / total) * 100
    st.metric("Current Attendance", f"{current_perc:.2f}%", delta=f"{current_perc - threshold:.2f}%")

    if current_perc < threshold:
        # Calculate classes needed to reach threshold
        # Formula: (attended + x) / (total + x) = threshold/100
        required = (threshold * total - 100 * attended) / (100 - threshold)
        st.warning(f"⚠️ You need to attend the next **{int(required) + 1}** classes straight.")
    else:
        # Calculate classes you can skip
        # Formula: attended / (total + x) = threshold/100
        can_skip = (100 * attended / threshold) - total
        st.success(f"✅ You can safely skip the next **{int(can_skip)}** classes.")
else:
    st.write("Enter your class counts to see the analysis.")

# Visualizing the Data
st.divider()
st.write("### Weekly Progress")
# Placeholder for a simple chart
chart_data = pd.DataFrame({'Day': ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'], 'Classes': [4, 3, 5, 2, 4]})
st.line_chart(chart_data.set_index('Day'))