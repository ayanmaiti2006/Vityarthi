import streamlit as st
import json
import os
from backend.processor import extract_text_from_pdf, extract_contact_info, analyze_resume

# Page Config
st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄")

st.title("📄 AI Resume Analyzer")
st.markdown("Upload a PDF resume to extract skills and contact information.")

# Load Skills Database
@st.cache_data
def get_skills():
    path = os.path.join("data", "skills.json")
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return ["Python", "Java", "React", "SQL"] # Backup skills

skills_list = get_skills()

# --- THIS IS THE MAGIC LINE THAT CREATES THE UPLOAD BUTTON ---
uploaded_file = st.file_uploader("Choose a Resume (PDF)", type="pdf")

# If a file is uploaded, process it
if uploaded_file is not None:
    with st.spinner('Analyzing the resume...'):
        # 1. Extract Text
        raw_text = extract_text_from_pdf(uploaded_file)
        
        # 2. Get Contact Details
        contact = extract_contact_info(raw_text)
        
        # 3. Perform NLP Analysis
        analysis = analyze_resume(raw_text, skills_list)
        
        # UI Display
        col1, col2 = st.columns(2)
        
        with col1:
            st.success("### Contact Info")
            st.write(f"**Email:** {contact['email']}")
            st.write(f"**Phone:** {contact['phone']}")
            
        with col2:
            st.metric(label="Resume Score", value=f"{analysis['score']}%")

        st.divider()
        
        st.subheader("🛠 Skills Detected")
        st.write(", ".join(analysis['skills']) if analysis['skills'] else "No matching skills found.")
        
        with st.expander("See Extracted Entities (NLP)"):
            st.write("**Identified Names:**", ", ".join(set(analysis['entities']['Persons'])))
            st.write("**Organizations:**", ", ".join(set(analysis['entities']['Organizations'])))