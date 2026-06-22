import streamlit as st
import streamlit.components.v1 as components

# 1. Page Global Configurations
st.set_page_config(
    page_title="CraftCV | Professional Resume Builder",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded" # Forces sidebar to open by default
)

# Inject Clean Custom Layout Styling for the Dashboard App Framework
st.markdown("""
    <style>
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
            background-color: transparent;
        }
        .stTabs [data-baseweb="tab"] {
            padding: 10px 16px;
            background-color: rgba(0,0,0,0.03);
            border-radius: 6px 6px 0px 0px;
            border: 1px solid transparent;
            transition: all 0.2s ease;
        }
        .stTabs [data-baseweb="tab"]:hover {
            background-color: rgba(0,0,0,0.06);
        }
        .stTabs [data-baseweb="tab"][aria-selected="true"] {
            background-color: white !important;
            border: 1px solid #e5e7eb;
            border-bottom: 2px solid #1E3A8A;
            font-weight: 600;
        }
        .stButton>button {
            border-radius: 6px;
            font-weight: 500;
        }
    </style>
""", unsafe_allow_html=True)

# Main Dashboard Title Header
st.markdown("<h1 style='text-align: center; margin-bottom: 5px;'>✨ CraftCV Studio</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #6b7280; font-size: 16px; margin-bottom: 30px;'>Design a stunning, presentation-ready CV in real-time.</p>", unsafe_allow_html=True)

# 2. Setup Persistent Variables / Dynamic Lists
if 'experience' not in st.session_state:
    st.session_state.experience = [{"company": "Tech Corp", "role": "Senior Engineer", "years": "2022 - Present", "details": "• Led a team of 4 engineers to rebuild core system architecture.\n• Optimized database pipelines, slashing page load latency by 40%."}]
if 'education' not in st.session_state:
    st.session_state.education = [{"institution": "State University", "degree": "B.S. Computer Science", "years": "2018 - 2022", "details": "GPA: 3.9/4.0, Dean's List all semesters"}]

# ==========================================
# ⚙️ SIDEBAR SETTINGS PANEL
# ==========================================
with st.sidebar:
    st.markdown("## ⚙️ Design Settings")
    st.markdown("Customize your CV structure and layout theme below.")
    st.markdown("---")
    
    cv_style = st.selectbox(
        "Visual Theme Template",
        ["Classic Executive (Chronological)", "Modern Slate (Asymmetric Sidebar)", "Minimalist Blueprint (Sleek Modern)"]
    )
    
    accent_color = st.color_picker("Theme Accent Color", "#1E3A8A")
    
    st.markdown("---")
    st.markdown("### 📏 Workspace Controls")
    # Interactive window adjusting height dynamically
    canvas_height = st.slider("Canvas Preview Height (px)", min_value=500, max_value=1200, value=800, step=50)
    
    st.markdown("---")
    st.markdown("### 💡 Quick Guide")
    st.info(
        "**To Export as PDF:**\n\n"
        "1. Click the blue button at the bottom of the canvas.\n"
        "2. Open the downloaded `.html` file in Chrome/Edge.\n"
        "3. Press **Ctrl + P** (or Cmd + P).\n"
        "4. Choose **Save as PDF** and make sure *'Background graphics'* is ticked!"
    )

# 3. Structural Layout Grid Allocation (Main Area)
col_form, col_preview = st.columns([1, 1.2], gap="large")

with col_form:
    st.markdown("<h3 style='margin-top:0;'>🛠️ Content Builder</h3>", unsafe_allow_html=True)
    
    # Left Form Controller using clean navigational Tabs
    tab_profile, tab_summary, tab_exp, tab_edu = st.tabs([
        "👤 Profile", "📝 Summary & Skills", "💼 Experience", "🎓 Education"
    ])
    
    with tab_profile:
        st.markdown("<br>", unsafe_allow_html=True)
        full_name = st.text_input("Full Name", "John Doe")
        title = st.text_input("Professional Title", "Senior Software Engineer")
        
        col1, col2 = st.columns(2)
        with col1:
            email = st.text_input("Email Address", "johndoe@example.com")
            phone = st.text_input("Phone Number", "+1 (555) 019-2834")
        with col2:
            location = st.text_input("Location", "New York, USA")
            linkedin = st.text_input("LinkedIn", "linkedin.com/in/johndoe")
            
        website = st.text_input("Portfolio / Website", "johndoe.dev")
        
    with tab_summary:
        st.markdown("<br>", unsafe_allow_html=True)
        summary = st.text_area(
            "Professional Summary Statement", 
            "Results-driven systems architect with over 5 years of experience specializing in highly scalable web systems, container infrastructure, and data pipeline tuning. Proven track record of delivering user-centric products.",
            height=120
        )
        skills_input = st.text_input(
            "Skills & Toolkits (Comma separated)", 
            "Python, React, AWS, SQL, Docker, Kubernetes, CI/CD, System Architecture"
        )
        skills_list = [s.strip() for s in skills_input.split(",") if s.strip()]

    with tab_exp:
        st.markdown("<br>", unsafe_allow_html=True)
        for i, exp in enumerate(st.session_state.experience):
            st.markdown(f"##### 💼 Position #{i+1}")
            col_c, col_r = st.columns(2)
            with col_c:
                st.session_state.experience[i]["company"] = st.text_input(f"Company Name", exp["company"], key=f"comp_{i}")
                st.session_state.experience[i]["years"] = st.text_input(f"Duration/Dates", exp["years"], key=f"years_exp_{i}")
            with col_r:
                st.session_state.experience[i]["role"] = st.text_input(f"Job Title", exp["role"], key=f"role_{i}")
            
            st.session_state.experience[i]["details"] = st.text_area(f"Responsibilities / Key Metrics", exp["details"], key=f"det_{i}", height=100)
            st.markdown("---")
            
        b1, b2 = st.columns(2)
        with b1:
            if st.button("➕ Add Job Entry", use_container_width=True):
                st.session_state.experience.append({"company": "", "role": "", "years": "", "details": ""})
                st.rerun()
        with b2:
            if st.button("➖ Remove Last Entry", use_container_width=True) and len(st.session_state.experience) > 1:
                st.session_state.experience.pop()
                st.rerun()

    with tab_edu:
        st.markdown("<br>", unsafe_allow_html=True)
        for i, edu in enumerate(st.session_state.education):
            st.markdown(f"##### 🎓 Credential #{i+1}")
            col_inst, col_deg = st.columns(2)
            with col_inst:
                st.session_state.education[i]["institution"] = st.text_input(f"Institution/University", edu["institution"], key=f"inst_{i}")
                st.session_state.education[i]["years"] = st.text_input(f"Graduation Dates", edu["years"], key=f"years_edu_{i}")
            with col_deg:
                st.session_state.education[i]["degree"] = st.text_input(f"Degree Framework", edu["degree"], key=f"deg_{i}")
                
            st.session_state.education[i]["details"] = st.text_input(f"Honors / Achievements / GPA", edu["details"], key=f"edu_det_{i}")
            st.markdown("---")
            
        eb1, eb2 = st.columns(2)
        with eb1:
            if st.button("➕ Add Education Entry", use_container_width=True):
                st.session_state.education.append({"institution": "", "degree": "", "years": "", "details": ""})
                st.rerun()
        with eb2:
            if st.button("➖ Remove Last Education", use_container_width=True) and len(st.session_state.education) > 1:
                st.session_state.education.pop()
                st.rerun()


# 4. Right Column: Graphic Canvas Rendering Panel
with col_preview:
    st.markdown("<h3 style='margin-top:0;'>🎨 Live Canvas</h3>", unsafe_allow_html=True)

    # Layout Compilation Engine
    def build_html_cv(style, accent):
        # Plain string CSS mapping to avoid brace conflict mistakes
        base_style = """
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');
            body {
                margin: 0;
                padding: 15px;
                background-color: #f8fafc;
            }
            .cv-paper-frame {
                font-family: 'Plus Jakarta Sans', sans-serif;
                color: #2c3e50;
                background-color: #ffffff;
                padding: 45px 50px;
                line-height: 1.6;
                font-size: 13.5px;
                border: 1px solid #e2e8f0;
                border-radius: 6px;
                box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.05);
                max-width: 820px;
                margin: 0 auto;
                min-height: 1000px;
                box-sizing: border-box;
            }
            .section-header-title {
                font-size: 14px;
                font-weight: 700;
                text-transform: uppercase;
                letter-spacing: 1.5px;
                margin-top: 24px;
                margin-bottom: 12px;
                padding-bottom: 6px;
            }
            .skill-pill {
                display: inline-block;
                background-color: #f1f5f9;
                color: #334155;
                padding: 4px 12px;
                margin: 4px 4px;
                border-radius: 20px;
                font-size: 12px;
                font-weight: 500;
                border: 1px solid #e2e8f0;
            }
            .job-title-line { font-weight: 700; font-size: 15px; color: #0f172a; }
            .date-right { float: right; color: #64748b; font-weight: 500; font-size: 13px; }
        </style>
        """

        skills_html = "".join([f'<span class="skill-pill">{s}</span>' for s in skills_list])
        
        exp_html = ""
        for exp in st.session_state.experience:
            if exp["company"] or exp["role"]:
                exp_html += f"""
                <div style="margin-bottom: 18px;">
                    <div><span class="job-title-line">{exp['role']}</span> <span class="date-right">{exp['years']}</span></div>
                    <div style="color:{accent}; font-weight:600; font-size:13.5px; margin-bottom: 6px;">{exp['company']}</div>
                    <div style="color:#475569; white-space: pre-line; font-size:13px; padding-left:2px;">{exp['details']}</div>
                </div>
                """
                
        edu_html = ""
        for edu in st.session_state.education:
            if edu["institution"] or edu["degree"]:
                edu_html += f"""
                <div style="margin-bottom: 14px;">
                    <div><span class="job-title-line">{edu['degree']}</span> <span class="date-right">{edu['years']}</span></div>
                    <div style="color:#475569; font-weight: 500; font-size:13.5px;">{edu['institution']}</div>
                    <div style="font-style: italic; color:#64748b; font-size: 12.5px; margin-top:2px;">{edu['details']}</div>
                </div>
                """

        if style == "Classic Executive (Chronological)":
            return f"""{base_style}
            <div class="cv-paper-frame">
                <div style="text-align: center; margin-bottom: 25px;">
                    <h1 style="margin: 0 0 4px 0; font-size: 32px; font-weight:800; color:#0f172a; letter-spacing:-0.5px;">{full_name}</h1>
                    <div style="font-size: 16px; font-weight: 600; color:{accent}; margin-bottom: 14px; text-transform: uppercase; letter-spacing:1px;">{title}</div>
                    <div style="color: #64748b; font-size: 13px; display: flex; justify-content: center; gap: 14px; flex-wrap: wrap;">
                        <span>📍 {location}</span><span>•</span><span>✉️ {email}</span><span>•</span><span>📞 {phone}</span>
                    </div>
                    <div style="color: #64748b; font-size: 13px; margin-top: 4px; display: flex; justify-content: center; gap: 14px;">
                        <span>🔗 {linkedin}</span><span>•</span><span>🌐 {website}</span>
                    </div>
                </div>
                <div class="section-header-title" style="border-bottom: 2px solid {accent}; color:{accent};">Professional Summary</div>
                <p style="margin-top: 5px; color:#334155; font-size:13.5px; text-align: justify;">{summary}</p>
                <div class="section-header-title" style="border-bottom: 2px solid {accent}; color:{accent};">Core Expertise</div>
                <div style="margin-top: 8px; margin-bottom: 10px;">{skills_html}</div>
                <div class="section-header-title" style="border-bottom: 2px solid {accent}; color:{accent};">Professional Experience</div>
                <div style="margin-top: 12px;">{exp_html}</div>
                <div class="section-header-title" style="border-bottom: 2px solid {accent}; color:{accent};">Education</div>
                <div style="margin-top: 12px;">{edu_html}</div>
            </div>"""
            
        elif style == "Modern Slate (Asymmetric Sidebar)":
            return f"""{base_style}
            <div class="cv-paper-frame" style="padding: 0; display: table; width: 100%; border-collapse: collapse;">
                <div style="display: table-row;">
                    <div style="display: table-cell; width: 34%; background-color: #f8fafc; border-right: 1px solid #e2e8f0; padding: 40px 30px; vertical-align: top;">
                        <h1 style="margin: 0 0 6px 0; font-size: 26px; font-weight:800; color:#0f172a; line-height:1.2; letter-spacing:-0.5px;">{full_name}</h1>
                        <div style="font-size: 13px; font-weight: 700; color:{accent}; text-transform: uppercase; letter-spacing:0.5px; margin-bottom: 30px;">{title}</div>
                        <div style="font-size: 12.5px; color: #334155; margin-bottom: 30px;">
                            <div style="font-weight:700; text-transform:uppercase; font-size:11px; color:#64748b; letter-spacing:0.5px; margin-bottom:8px;">Contact Details</div>
                            <div style="margin-bottom: 10px;">📍 {location}</div>
                            <div style="margin-bottom: 10px;">✉️ {email}</div>
                            <div style="margin-bottom: 10px;">📞 {phone}</div>
                            <div style="margin-bottom: 10px;">🔗 {linkedin}</div>
                            <div style="margin-bottom: 10px;">🌐 {website}</div>
                        </div>
                        <div style="font-weight:700; text-transform:uppercase; font-size:11px; color:#64748b; letter-spacing:0.5px; margin-bottom:12px;">Expertise Focus</div>
                        <div>{skills_html}</div>
                    </div>
                    <div style="display: table-cell; width: 66%; padding: 40px 35px; vertical-align: top;">
                        <div style="font-size: 13px; font-weight: 800; text-transform: uppercase; color:{accent}; margin-bottom: 10px; letter-spacing: 1px;">Profile Overview</div>
                        <p style="margin-top: 0; color:#334155; margin-bottom: 25px; text-align: justify; font-size:13.5px;">{summary}</p>
                        <div style="font-size: 13px; font-weight: 800; text-transform: uppercase; color:{accent}; margin-bottom: 16px; letter-spacing: 1px; border-top: 1px solid #e2e8f0; padding-top:18px;">Experience Framework</div>
                        <div>{exp_html}</div>
                        <div style="font-size: 13px; font-weight: 800; text-transform: uppercase; color:{accent}; margin-top: 12px; margin-bottom: 16px; letter-spacing: 1px; border-top: 1px solid #e2e8f0; padding-top:18px;">Education Framework</div>
                        <div>{edu_html}</div>
                    </div>
                </div>
            </div>"""
            
        else:
            return f"""{base_style}
            <div class="cv-paper-frame" style="border: none; box-shadow: none; padding: 20px 10px;">
                <div style="margin-bottom: 35px; border-bottom: 1px solid #0f172a; padding-bottom: 20px;">
                    <h1 style="margin: 0; font-size: 36px; font-weight: 300; letter-spacing: -1px; color: #0f172a;">{full_name.upper()}</h1>
                    <div style="font-size: 13px; letter-spacing: 3px; text-transform: uppercase; color: {accent}; font-weight: 700; margin-top: 6px; margin-bottom: 16px;">{title}</div>
                    <div style="color: #475569; font-size: 12.5px; display:flex; flex-wrap:wrap; gap:16px;">
                        <span>{location}</span><span>|</span><span>{email}</span><span>|</span><span>{phone}</span><span>|</span><span>{linkedin}</span>
                    </div>
                </div>
                <div style="margin-bottom: 25px;">
                    <p style="margin: 0 0 14px 0; color:#334155; text-align: justify;">{summary}</p>
                    <div style="margin-top: 5px;">{skills_html}</div>
                </div>
                <div style="margin-top: 30px;">
                    <div style="font-weight: 800; color:#0f172a; font-size:12.5px; text-transform:uppercase; margin-bottom:15px; letter-spacing:1px; border-bottom: 1px solid #e2e8f0; padding-bottom:4px;">Experience Framework</div>
                    {exp_html}
                </div>
                <div style="margin-top: 30px;">
                    <div style="font-weight: 800; color:#0f172a; font-size:12.5px; text-transform:uppercase; margin-bottom:15px; letter-spacing:1px; border-bottom: 1px solid #e2e8f0; padding-bottom:4px;">Education</div>
                    {edu_html}
                </div>
            </div>"""

    compiled_cv = build_html_cv(cv_style, accent_color)
    
    # Render Canvas inside an isolated sandbox using your custom sidebar slider variable!
    components.html(compiled_cv, height=canvas_height, scrolling=True)
    
    # Export Engine Download Matrix Block
    st.markdown("<br>", unsafe_allow_html=True)
    st.download_button(
        label="📥 Download Production-Ready HTML File",
        data=compiled_cv,
        file_name=f"{full_name.replace(' ', '_')}_CV.html",
        mime="text/html",
        use_container_width=True
    )
    st.markdown(
        "<p style='text-align: center; font-size: 13px; color: #64748b;'>💡 <b>Tip:</b> Open the downloaded file in your browser, click <b>Print (Ctrl+P)</b>, and choose <i>'Save as PDF'</i> with background graphics enabled.</p>", 
        unsafe_allow_html=True
    )