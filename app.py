import streamlit as st
import os
from main import talent_flow_crew # We import your existing crew

st.set_page_config(page_title="Talent-Flow AI", layout="centered")

st.title("🚀 Talent-Flow: AI Recruitment")
st.subheader("M.Tech AI Project - MPSTME")

# 1. Sidebar for API Key check
with st.sidebar:
    st.success("Gemini 2.5 Flash Connected" if os.getenv("GEMINI_API_KEY") else "API Key Missing!")

# 2. File Upload
uploaded_file = st.file_uploader("Upload Candidate Resume (PDF)", type=["pdf"])

if uploaded_file:
    # Save the uploaded file to the 'resumes' folder
    with open(os.path.join("resumes", "sample_resume.pdf"), "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    st.info("Resume received! Agents are ready.")

    if st.button("Start AI Screening"):
        with st.status("Agents are analyzing the resume...", expanded=True) as status:
            # This calls your CrewAI logic
            result = talent_flow_crew.kickoff()
            status.update(label="Screening Complete!", state="complete", expanded=False)
        
        st.header("📋 Recruitment Report")
        st.markdown(result)