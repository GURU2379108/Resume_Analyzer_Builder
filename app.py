import streamlit as st
import pandas as pd
import json
import matplotlib.pyplot as plt
from collections import Counter
from database import (init_db, register_user, login_user, save_resume, save_analysis, 
                      get_user_resumes, get_analysis, get_all_users, get_all_resumes_admin,
                      get_total_users, get_total_resumes, get_average_ats_score, 
                      get_all_skills, get_ats_scores, get_upload_trends)
from pdf_parser import extract_text
from ai_analyzer import analyze_resume
from report_generator import create_report, generate_resume_pdf
import io
import time

st.set_page_config(page_title="AI Resume Analyzer & Builder", layout="wide", page_icon="📄")

# Initialize DB
init_db()

# Custom CSS
st.markdown("""
<style>
    .stProgress .st-bo { background-color: #4CAF50; }
    .stButton>button { background-color: #4CAF50; color: white; border-radius: 5px; }
</style>
""", unsafe_allow_html=True)

if 'user' not in st.session_state:
    st.session_state['user'] = None

def login_register_page():
    st.title("Welcome to AI Resume Analyzer & Builder")
    tab1, tab2 = st.tabs(["Login", "Register"])
    
    with tab1:
        st.subheader("Login to your account")
        email = st.text_input("Email", key="login_email")
        password = st.text_input("Password", type="password", key="login_pass")
        if st.button("Login"):
            user = login_user(email, password)
            if user:
                # user is (id, name, email, role)
                st.session_state['user'] = user
                st.success(f"Logged in successfully as {user[3].upper()}!")
                time.sleep(1)
                st.rerun()
            else:
                st.error("Invalid credentials!")

    with tab2:
        st.subheader("Create a new User account")
        new_name = st.text_input("Full Name")
        new_email = st.text_input("Email", key="reg_email")
        new_pass = st.text_input("Password", type="password", key="reg_pass")
        if st.button("Register"):
            if new_name and new_email and new_pass:
                if register_user(new_name, new_email, new_pass):
                    st.success("Registration successful! Please login.")
                else:
                    st.error("Email already exists!")
            else:
                st.error("Please fill all fields.")

def render_admin_dashboard():
    st.header("🛡️ Admin Dashboard & Analytics")
    
    # 1. Stats row
    col1, col2, col3, col4 = st.columns(4)
    total_users = get_total_users()
    total_resumes = get_total_resumes()
    avg_ats = get_average_ats_score()
    
    # Process Skills
    raw_skills = get_all_skills()
    all_skills_flat = []
    for s_json in raw_skills:
        try:
            skills_list = json.loads(s_json)
            all_skills_flat.extend([s.strip().title() for s in skills_list])
        except:
            pass
            
    top_skill = "N/A"
    if all_skills_flat:
        top_skill = Counter(all_skills_flat).most_common(1)[0][0]
        
    col1.metric("Total Users", total_users)
    col2.metric("Total Resumes Uploaded", total_resumes)
    col3.metric("Average ATS Score", f"{avg_ats}/100")
    col4.metric("Top Skill Detected", top_skill)
    
    st.markdown("---")
    
    # 2. Charts
    c1, c2, c3 = st.columns(3)
    
    with c1:
        st.subheader("Top 10 Skills Detected")
        if all_skills_flat:
            skill_counts = Counter(all_skills_flat).most_common(10)
            df_skills = pd.DataFrame(skill_counts, columns=['Skill', 'Count']).set_index('Skill')
            st.bar_chart(df_skills)
        else:
            st.info("Not enough data.")
            
    with c2:
        st.subheader("ATS Score Distribution")
        scores = get_ats_scores()
        if scores:
            low = sum(1 for s in scores if s < 50)
            medium = sum(1 for s in scores if 50 <= s <= 75)
            high = sum(1 for s in scores if s > 75)
            
            fig, ax = plt.subplots()
            ax.pie([low, medium, high], labels=['Low (<50)', 'Medium (50-75)', 'High (>75)'], autopct='%1.1f%%', colors=['#ff9999','#66b3ff','#99ff99'])
            ax.axis('equal')
            st.pyplot(fig)
        else:
            st.info("Not enough data.")
            
    with c3:
        st.subheader("Upload Trend Over Time")
        trends = get_upload_trends()
        if trends:
            df_trends = pd.DataFrame(trends, columns=['Date', 'Count']).set_index('Date')
            st.line_chart(df_trends)
        else:
            st.info("Not enough data.")

    st.markdown("---")
    
    # 3. Reports & Downloads
    st.header("📂 Download Reports")
    resumes = get_all_resumes_admin()
    if resumes:
        df_resumes = pd.DataFrame(resumes, columns=["Resume ID", "User Name", "User Email", "File Name", "Upload Date"])
        st.dataframe(df_resumes, use_container_width=True)
        
        selected_resume = st.selectbox("Select a User's Resume to Download the 5 Reports:", df_resumes['Resume ID'].tolist(), 
                                     format_func=lambda x: f"ID: {x} - {df_resumes[df_resumes['Resume ID'] == x]['File Name'].values[0]} ({df_resumes[df_resumes['Resume ID'] == x]['User Name'].values[0]})")
        if selected_resume:
            analysis = get_analysis(selected_resume)
            if analysis:
                st.success("Analysis record found! You can download the 5 reports below.")
                rc1, rc2, rc3, rc4, rc5 = st.columns(5)
                
                score = analysis[2]
                summary_text = analysis[3]
                skills_list = json.loads(analysis[4]) if analysis[4] else []
                missing_list = json.loads(analysis[5]) if analysis[5] else []
                sugs_list = json.loads(analysis[6]) if analysis[6] else []
                
                def admin_create_download(col, title, sections, filename):
                    pdf_buffer = create_report(title, sections)
                    with col:
                        st.download_button(label=title, data=pdf_buffer, file_name=filename, mime="application/pdf", key=f"admin_{filename}")
                        
                admin_create_download(rc1, "Summary", [("Resume Summary", summary_text)], f"user_{selected_resume}_summary.pdf")
                admin_create_download(rc2, "ATS Score", [("ATS Compatibility", f"Score: {score}/100\nBased on keywords and formatting.")], f"user_{selected_resume}_ats.pdf")
                admin_create_download(rc3, "Skills Gap", [("Found Skills", skills_list), ("Missing Skills", missing_list)], f"user_{selected_resume}_skills.pdf")
                admin_create_download(rc4, "Keyword Opt", [("Keyword Optimization", sugs_list)], f"user_{selected_resume}_keyword.pdf")
                admin_create_download(rc5, "Improvements", [("Improvement Recommendations", sugs_list)], f"user_{selected_resume}_improve.pdf")
            else:
                st.warning("No AI Analysis has been generated for this resume yet.")
    else:
        st.info("No resumes uploaded yet.")

def main_app():
    user_name = st.session_state['user'][1]
    user_role = st.session_state['user'][3]
    
    st.sidebar.title(f"Hello, {user_name} ({user_role.upper()})")
    if st.sidebar.button("Logout"):
        st.session_state['user'] = None
        st.rerun()
        
    st.sidebar.markdown("---")
    
    is_admin = (user_role == 'admin')
    
    if is_admin:
        menu = ["Admin Dashboard & Reports"]
    else:
        menu = ["Upload & Analyze", "Resume Builder", "My Dashboard"]
        
    choice = st.sidebar.radio("Navigation", menu)
    
    if choice == "Admin Dashboard & Reports":
        render_admin_dashboard()
        
    elif choice == "Upload & Analyze":
        st.header("📄 Upload & Analyze Resume")
        uploaded_file = st.file_uploader("Upload your resume (PDF/DOCX)", type=["pdf", "docx"])
        
        if uploaded_file is not None:
            st.success(f"File '{uploaded_file.name}' uploaded successfully!")
            with st.spinner("Extracting text..."):
                text = extract_text(uploaded_file)
                
            if not text:
                st.error("Could not extract text from the file.")
                return
                
            if st.button("Analyze with AI 🧠"):
                with st.spinner("Analyzing resume against ATS standards..."):
                    resume_id = save_resume(st.session_state['user'][0], uploaded_file.name, text)
                    st.session_state['current_resume_id'] = resume_id
                    analysis = analyze_resume(text)
                    
                    if analysis:
                        save_analysis(resume_id, analysis.get('ats_score', 0), analysis.get('summary', ''), 
                                      json.dumps(analysis.get('skills', [])), json.dumps(analysis.get('missing_skills', [])), 
                                      json.dumps(analysis.get('keyword_optimization_suggestions', []) + analysis.get('improvement_recommendations', [])))
                        st.success("Analysis Complete!")
                        st.session_state['current_analysis'] = analysis
                        st.rerun()
                    else:
                        st.error("Failed to analyze resume.")
        
        if 'current_analysis' in st.session_state and st.session_state.get('current_resume_id'):
            st.markdown("---")
            st.header("📊 Analysis Results (View Only)")
            
            analysis = st.session_state['current_analysis']
            score = analysis.get('ats_score', 0)
            st.subheader("ATS Compatibility Score")
            st.progress(score / 100)
            st.markdown(f"**Score: {score}/100**")
            
            col1, col2 = st.columns(2)
            with col1:
                st.subheader("📝 Summary")
                st.write(analysis.get('summary', ''))
                st.subheader("✅ Identified Skills")
                for skill in analysis.get('skills', []):
                    st.markdown(f"- {skill}")
            with col2:
                st.subheader("⚠️ Missing Skills")
                for skill in analysis.get('missing_skills', []):
                    st.markdown(f"- <span style='color:red'>{skill}</span>", unsafe_allow_html=True)
                    
            st.subheader("💡 Suggestions for Improvement")
            for sug in analysis.get('keyword_optimization_suggestions', []) + analysis.get('improvement_recommendations', []):
                st.info(sug)
                
            st.warning("Note: Downloading detailed PDF reports is restricted to Administrators.")

    elif choice == "Resume Builder":
        st.header("🛠️ ATS-Friendly Resume Builder")
        st.markdown("Generate a professionally formatted, ATS-friendly resume.")
        with st.form("resume_builder_form"):
            col1, col2 = st.columns(2)
            with col1:
                name = st.text_input("Full Name")
                email = st.text_input("Email")
            with col2:
                phone = st.text_input("Phone Number")
                linkedin = st.text_input("LinkedIn / Portfolio URL")
                
            summary = st.text_area("Professional Summary")
            skills = st.text_area("Skills (Comma separated)")
            experience = st.text_area("Experience (Format: Job Title - Company | Dates \n Description)")
            projects = st.text_area("Projects (Format: Project Name | Tech Stack \n Description)")
            education = st.text_area("Education (Format: Degree - Institution | Year)")
            submit = st.form_submit_button("Generate Resume")
            
        if submit:
            if name and email:
                data = {'name': name, 'email': email, 'phone': phone, 'linkedin': linkedin,
                        'summary': summary, 'skills': skills, 'experience': experience,
                        'projects': projects, 'education': education}
                pdf_buffer = generate_resume_pdf(data)
                st.success("Resume Generated Successfully!")
                st.download_button("Download Generated Resume PDF", data=pdf_buffer, file_name=f"{name.replace(' ', '_')}_Resume.pdf", mime="application/pdf")
            else:
                st.error("Name and Email are required fields.")

    elif choice == "My Dashboard":
        st.header("📈 My Past Analyses")
        resumes = get_user_resumes(st.session_state['user'][0])
        if resumes:
            df = pd.DataFrame(resumes, columns=['ID', 'User ID', 'File Name', 'Upload Date', 'Text'])
            selected_resume_id = st.selectbox("Select a resume to view its past analysis:", df['ID'].tolist(), 
                                              format_func=lambda x: df[df['ID'] == x]['File Name'].values[0] + " (" + df[df['ID'] == x]['Upload Date'].values[0] + ")")
            if selected_resume_id:
                analysis = get_analysis(selected_resume_id)
                if analysis:
                    st.write(f"**ATS Score:** {analysis[2]}/100")
                    st.progress(analysis[2]/100)
                    st.write("**Summary:**", analysis[3])
                    c1, c2 = st.columns(2)
                    with c1:
                        st.write("**Skills:**")
                        for s in (json.loads(analysis[4]) if analysis[4] else []): st.write(f"- {s}")
                    with c2:
                        st.write("**Missing Skills:**")
                        for m in (json.loads(analysis[5]) if analysis[5] else []): st.write(f"- {m}")
                    st.write("**Suggestions:**")
                    for s in (json.loads(analysis[6]) if analysis[6] else []): st.write(f"- {s}")
                else:
                    st.info("No AI Analysis found for this resume.")
        else:
            st.info("You haven't uploaded any resumes yet.")

if __name__ == "__main__":
    if st.session_state['user'] is None:
        login_register_page()
    else:
        main_app()
