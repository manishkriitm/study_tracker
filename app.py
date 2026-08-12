import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Initialize log
if "study_log" not in st.session_state:
    st.session_state.study_log = pd.DataFrame(columns=["Name", "Subject", "Topic", "Hours", "Date"])

# Input form
st.title("Study Progress Tracker")
name = st.text_input("Name")
subject = st.text_input("Subject")
topic = st.text_input("Topic")
hours = st.number_input("Hours", min_value=0.5, step=0.5)

if st.button("Add Entry"):
    st.session_state.study_log = pd.concat([
        st.session_state.study_log,
        pd.DataFrame([{"Name": name, "Subject": subject, "Topic": topic, "Hours": hours, "Date": pd.Timestamp.now()}])
    ], ignore_index=True)

# Show log
st.write(st.session_state.study_log)

# Plot progress
if not st.session_state.study_log.empty:
    subject_hours = st.session_state.study_log.groupby("Subject")["Hours"].sum()
    st.bar_chart(subject_hours)
