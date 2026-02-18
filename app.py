import streamlit as st
import pandas as pd
from PIL import Image
import time

# Set page configuration
st.set_page_config(
    page_title="Kent Dominic Abadiano | Portfolio",
    page_icon="👨‍💻",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Modern CSS with Clean Design
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #f0f3f7 100%);
        min-height: 100vh;
    }
    
    /* Clean Cards */
    .glass-card {
        background: white;
        border-radius: 20px;
        padding: 28px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.06);
        border: 1px solid rgba(0, 0, 0, 0.04);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }
    
    .glass-card:hover {
        transform: translateY(-8px);
        box-shadow: 0 12px 40px rgba(0, 0, 0, 0.1);
    }
    
    /* Hero Section */
    .hero-container {
        text-align: center;
        padding: 80px 20px 60px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 30px;
        color: white;
        margin-bottom: 40px;
    }
    
    .hero-title {
        font-size: 3.2rem;
        font-weight: 700;
        margin-bottom: 12px;
        letter-spacing: -0.5px;
    }
    
    .hero-subtitle {
        font-size: 1.2rem;
        font-weight: 400;
        opacity: 0.95;
        margin-bottom: 2rem;
    }
    
    /* Modern Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
        background: transparent;
        padding: 0;
        border-bottom: 2px solid rgba(0, 0, 0, 0.08);
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        background: transparent;
        border-radius: 12px;
        color: rgba(0, 0, 0, 0.6);
        font-weight: 500;
        transition: all 0.3s ease;
        border-bottom: 3px solid transparent;
    }
    
    .stTabs [aria-selected="true"] {
        background: transparent !important;
        color: #667eea !important;
        border-bottom: 3px solid #667eea !important;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        color: #667eea;
        background: rgba(102, 126, 234, 0.05);
    }
    
    /* Modern Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 12px 28px;
        font-weight: 600;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        transition: all 0.3s ease;
        font-size: 0.95rem;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
    }
    
    /* Form Inputs */
    .stTextInput > div > div > input, 
    .stTextArea > div > div > textarea {
        border: 2px solid rgba(0, 0, 0, 0.08) !important;
        border-radius: 12px !important;
        padding: 12px 16px !important;
        background: white !important;
        transition: all 0.3s ease !important;
        font-size: 0.95rem !important;
    }
    
    .stTextInput > div > div > input:focus, 
    .stTextArea > div > div > textarea:focus {
        border-color: #667eea !important;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1) !important;
    }
    
    /* Metric Cards */
    .metric-card {
        background: white;
        padding: 32px 24px;
        border-radius: 20px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.06);
        text-align: center;
        transition: all 0.3s ease;
        border: 1px solid rgba(0, 0, 0, 0.04);
    }
    
    .metric-card:hover {
        transform: translateY(-8px);
        box-shadow: 0 12px 40px rgba(0, 0, 0, 0.1);
    }
    
    .metric-value {
        font-size: 2.8rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 8px;
    }
    
    .metric-label {
        color: #666;
        font-weight: 500;
        font-size: 0.95rem;
    }
    
    /* Project Cards */
    .project-card {
        background: white;
        border-radius: 20px;
        overflow: hidden;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.06);
        transition: all 0.3s ease;
        border: 1px solid rgba(0, 0, 0, 0.04);
    }
    
    .project-card:hover {
        transform: translateY(-8px);
        box-shadow: 0 12px 40px rgba(0, 0, 0, 0.1);
    }
    
    /* Skills Progress Bar */
    .skill-bar {
        background: rgba(0, 0, 0, 0.06);
        border-radius: 10px;
        height: 6px;
        overflow: hidden;
    }
    
    .skill-progress {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        height: 100%;
        border-radius: 10px;
        transition: width 0.6s cubic-bezier(0.4, 0, 0.2, 1);
    }
    
    /* Fun Fact Cards */
    .fact-card {
        background: white;
        padding: 20px 24px;
        border-radius: 16px;
        margin: 10px 0;
        box-shadow: 0 2px 12px rgba(0, 0, 0, 0.05);
        border-left: 4px solid #667eea;
        transition: all 0.3s ease;
        border: 1px solid rgba(0, 0, 0, 0.04);
    }
    
    .fact-card:hover {
        transform: translateX(6px);
        box-shadow: 0 6px 24px rgba(0, 0, 0, 0.1);
    }
    
    /* Section Titles */
    .section-title {
        font-size: 2.2rem;
        font-weight: 700;
        color: #1a1a1a;
        margin-bottom: 32px;
        letter-spacing: -0.5px;
    }
    
    /* Profile Image */
    .profile-container img {
        border-radius: 50%;
        border: 6px solid white;
        box-shadow: 0 12px 40px rgba(102, 126, 234, 0.2);
    }
    
    /* Badge Styles */
    .badge {
        background: linear-gradient(135deg, #667eea15, #764ba215);
        padding: 8px 16px;
        border-radius: 20px;
        color: #667eea;
        font-weight: 500;
        font-size: 0.9rem;
        border: 1px solid rgba(102, 126, 234, 0.2);
    }
    
    .tech-badge {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
        padding: 8px 16px;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 500;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 50px 20px;
        color: rgba(0, 0, 0, 0.5);
        border-top: 1px solid rgba(0, 0, 0, 0.08);
        margin-top: 60px;
    }
    
    .footer p {
        margin: 4px 0;
        font-size: 0.9rem;
    }
    </style>
    """, unsafe_allow_html=True)

# Modern Navigation with Icons
tab_icons = ["🏠", "👤", "⚡", "🚀", "📧", "🎉"]
tab_labels = ["Home", "About", "Skills", "Projects", "Contact", "Fun Facts"]
tabs = st.tabs([f"{icon} {label}" for icon, label in zip(tab_icons, tab_labels)])

# Tab 1: Home
with tabs[0]:
    st.markdown('<h1 class="hero-title">Kent Dominic Abadiano</h1>', unsafe_allow_html=True)
    st.markdown('<p class="hero-subtitle">Full-Stack Developer & AI Enthusiast</p>', unsafe_allow_html=True)
    
    # Profile Photo with modern container
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown('<div class="profile-container">', unsafe_allow_html=True)
        try:
            profile_image = Image.open("profile.jpg")
            st.image(profile_image, width=220, use_container_width=False)
        except:
            st.image("https://api.dicebear.com/7.x/avataaars/svg?seed=Kent", width=220)
        st.markdown('</div>', unsafe_allow_html=True)
    
    
    # Modern Stats Cards
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown('''
        <div class="metric-card">
            <div class="metric-value">5+</div>
            <div class="metric-label">Years Experience</div>
        </div>
        ''', unsafe_allow_html=True)
    
    with col2:
        st.markdown('''
        <div class="metric-card">
            <div class="metric-value">20+</div>
            <div class="metric-label">Projects Completed</div>
        </div>
        ''', unsafe_allow_html=True)
    
    with col3:
        st.markdown('''
        <div class="metric-card">
            <div class="metric-value">10+</div>
            <div class="metric-label">Tech Skills</div>
        </div>
        ''', unsafe_allow_html=True)

# Tab 2: About
with tabs[1]:
    st.markdown('<h2 class="section-title">👤 About Me</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown('''
        <div class="glass-card">
            <h3 style="color: #667eea; margin-bottom: 16px;">Hello, I'm Kent! 👋</h3>
            <p style="font-size: 1.1rem; line-height: 1.8; color: #444;">
                A passionate <strong>Software Developer</strong> based in Philippines. 
                I specialize in building scalable web applications and exploring cutting-edge AI technologies.
            </p>
            <br>
            <div style="display: flex; gap: 16px; flex-wrap: wrap;">
                <span style="background: linear-gradient(135deg, #667eea20, #764ba220); padding: 8px 16px; border-radius: 20px; color: #667eea; font-weight: 500;">💻 IT student</span>
                <span style="background: linear-gradient(135deg, #667eea20, #764ba220); padding: 8px 16px; border-radius: 20px; color: #667eea; font-weight: 500;">🤖 AI Enthusiast</span>
                <span style="background: linear-gradient(135deg, #667eea20, #764ba220); padding: 8px 16px; border-radius: 20px; color: #667eea; font-weight: 500;">🌟 Open Source</span>
            </div>
        </div>
        ''', unsafe_allow_html=True)
    
    with col2:
        st.markdown('''
        <div class="glass-card" style="text-align: center;">
            <h4 style="color: #667eea; margin-bottom: 16px;">Current Focus</h4>
            <p style="color: #666;">Game Development<br> Sustainable Tech<br> Mobile Development</p>
        </div>
        ''', unsafe_allow_html=True)

# Tab 3: Skills
with tabs[2]:
    st.markdown('<h2 class="section-title">⚡ Skills & Expertise</h2>', unsafe_allow_html=True)
    
    skills_data = {
        "Python": 80,
        "Machine Learning": 55,
        "JavaScript": 70,
        "React": 75,
        "Data Analysis": 52,
        "Cloud (AWS/Azure)": 60
    }
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.subheader("Technical Skills")
        
        for skill, level in skills_data.items():
            st.markdown(f'''
            <div style="margin: 16px 0;">
                <div style="display: flex; justify-content: space-between; margin-bottom: 8px;">
                    <span style="font-weight: 600; color: #444;">{skill}</span>
                    <span style="color: #667eea; font-weight: 600;">{level}%</span>
                </div>
                <div class="skill-bar">
                    <div class="skill-progress" style="width: {level}%"></div>
                </div>
            </div>
            ''', unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.subheader("Tools & Technologies")
        
        tools = ["Docker", "Git", "PostgreSQL", "MongoDB", "Redis"]
        
        st.markdown('<div style="display: flex; flex-wrap: wrap; gap: 8px;">', unsafe_allow_html=True)
        for tool in tools:
            st.markdown(f'''
            <span style="background: linear-gradient(135deg, #667eea, #764ba2); color: white; padding: 8px 16px; border-radius: 20px; font-size: 0.9rem;">
                {tool}
            </span>
            ''', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

# Tab 4: Projects
with tabs[3]:
    st.markdown('<h2 class="section-title">🚀 Featured Projects</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('''
        <div class="project-card">
            <div style="background: linear-gradient(135deg, #667eea, #764ba2); height: 120px; display: flex; align-items: center; justify-content: center;">
                <span style="font-size: 3rem;">🛍️</span>
            </div>
            <div style="padding: 24px;">
                <h3 style="color: #333; margin-bottom: 8px;">Kent Wardrobe</h3>
                <p style="color: #666; margin-bottom: 16px;">Full-stack e-commerce platform for fashion retail with modern UI and seamless checkout</p>
                <div style="display: flex; gap: 8px; flex-wrap: wrap;">
                    <span style="background: #f0f0f0; padding: 4px 12px; border-radius: 12px; font-size: 0.8rem; color: #666;">React</span>
                    <span style="background: #f0f0f0; padding: 4px 12px; border-radius: 12px; font-size: 0.8rem; color: #666;">Node.js</span>
                    <span style="background: #f0f0f0; padding: 4px 12px; border-radius: 12px; font-size: 0.8rem; color: #666;">MongoDB</span>
                </div>
            </div>
        </div>
        ''', unsafe_allow_html=True)
        if st.button("🔗 View on GitHub", key="project1"):
            st.markdown("[Kent Wardrobe Frontend](https://github.com/charuzur/KentWardrobe-Frontend)")
    
    with col2:
        st.markdown('''
        <div class="project-card">
            <div style="background: linear-gradient(135deg, #f093fb, #f5576c); height: 120px; display: flex; align-items: center; justify-content: center;">
                <span style="font-size: 3rem;">⚔️</span>
            </div>
            <div style="padding: 24px;">
                <h3 style="color: #333; margin-bottom: 8px;">Dungeon Crawler</h3>
                <p style="color: #666; margin-bottom: 16px;">2D roguelike game with procedural dungeon generation, combat mechanics & progression</p>
                <div style="display: flex; gap: 8px; flex-wrap: wrap;">
                    <span style="background: #f0f0f0; padding: 4px 12px; border-radius: 12px; font-size: 0.8rem; color: #666;">Game Dev</span>
                    <span style="background: #f0f0f0; padding: 4px 12px; border-radius: 12px; font-size: 0.8rem; color: #666;">2D Graphics</span>
                    <span style="background: #f0f0f0; padding: 4px 12px; border-radius: 12px; font-size: 0.8rem; color: #666;">Roguelike</span>
                </div>
            </div>
        </div>
        ''', unsafe_allow_html=True)
        if st.button("🔗 View on GitHub", key="project2"):
            st.markdown("[Dungeon Crawler](https://github.com/KapitanKent/Rougelike-game)")
    
    st.markdown("<div style='height: 20px;'></div>", unsafe_allow_html=True)
    
    col3, col4 = st.columns(2)
    
    with col3:
        st.markdown('''
        <div class="project-card">
            <div style="background: linear-gradient(135deg, #4facfe, #00f2fe); height: 120px; display: flex; align-items: center; justify-content: center;">
                <span style="font-size: 3rem;">📝</span>
            </div>
            <div style="padding: 24px;">
                <h3 style="color: #333; margin-bottom: 8px;">Sulat</h3>
                <p style="color: #666; margin-bottom: 16px;">Elegant note-taking application with rich text editing, organization & cloud sync</p>
                <div style="display: flex; gap: 8px; flex-wrap: wrap;">
                    <span style="background: #f0f0f0; padding: 4px 12px; border-radius: 12px; font-size: 0.8rem; color: #666;">React</span>
                    <span style="background: #f0f0f0; padding: 4px 12px; border-radius: 12px; font-size: 0.8rem; color: #666;">Firebase</span>
                    <span style="background: #f0f0f0; padding: 4px 12px; border-radius: 12px; font-size: 0.8rem; color: #666;">UI/UX</span>
                </div>
            </div>
        </div>
        ''', unsafe_allow_html=True)
        if st.button("🔗 View on GitHub", key="project3"):
            st.markdown("[Sulat](https://github.com/vnBan/Sulat)")

# Tab 5: Contact
with tabs[4]:
    st.markdown('<h2 class="section-title">📧 Get In Touch</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        with st.form("contact_form"):
            col_a, col_b = st.columns(2)
            with col_a:
                name = st.text_input("👤 Your Name", placeholder="John Doe")
            with col_b:
                email = st.text_input("📧 Your Email", placeholder="john@example.com")
            
            subject = st.text_input("📝 Subject", placeholder="Project Inquiry")
            message = st.text_area("💬 Message", placeholder="Tell me about your project...", height=150)
            
            submitted = st.form_submit_button("🚀 Send Message", use_container_width=True)
            
            if submitted:
                st.success("✅ Message sent successfully! I'll get back to you soon.")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="glass-card" style="text-align: center;">', unsafe_allow_html=True)
        st.markdown('<h4 style="color: #667eea; margin-bottom: 20px; font-size: 1.1rem;">Connect With Me</h4>', unsafe_allow_html=True)
        
        social_cols = st.columns(3)
        with social_cols[0]:
            if st.button("💼 LinkedIn", key="linkedin"):
                st.info("www.linkedin.com/in/kent-abadiano-038b632b9")
        with social_cols[1]:
            if st.button("🐙 GitHub", key="github"):
                st.info("github.com/KapitanKent")
        with social_cols[2]:
            if st.button("� Facebook", key="facebook"):
                st.info("facebook.com/kentdominic.ii")
        
        st.markdown("""
        <div style="margin-top: 24px; padding-top: 20px; border-top: 1px solid rgba(0,0,0,0.08);">
            <p style="color: #666; margin: 8px 0; font-size: 0.9rem;">
                📍 Cebu, Philippines
            </p>
            <p style="color: #666; margin: 8px 0; font-size: 0.9rem;">
                ✉️ Abadianokent77@gmail.com
            </p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

# Tab 6: Fun Facts
with tabs[5]:
    st.markdown('<h2 class="section-title">🎉 Fun Facts</h2>', unsafe_allow_html=True)
    
    facts = [
        ("⛰️", "Loves Camping!"),
        ("⌨️", "Favorite font: Fira Code with ligatures"),
        ("✈️", "Traveled many places"),
        ("🧩", "Rubik's cube personal best: 2 minutes"),
        ("☕", "Powered by coffee and curiosity"),
        ("💻", "Vibe coder since 2020 HAHAHAHA")
    ]
    
    col1, col2 = st.columns(2)
    
    for i, (icon, fact) in enumerate(facts):
        with col1 if i % 2 == 0 else col2:
            st.markdown(f'''
            <div class="fact-card">
                <span style="font-size: 1.4rem; margin-right: 12px;">{icon}</span>
                <span style="color: #444; font-weight: 500;">{fact}</span>
            </div>
            ''', unsafe_allow_html=True)
    
    st.markdown("<div style='height: 20px;'></div>", unsafe_allow_html=True)
    
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown('<h4 style="color: #667eea; margin-bottom: 12px;">🎯 Quick Challenge</h4>', unsafe_allow_html=True)
    st.markdown('<p style="color: #666; margin-bottom: 16px;">Can you guess my age?</p>', unsafe_allow_html=True)
    
    col_a, col_b = st.columns([3, 1])
    with col_a:
        age = st.slider("", 18, 50, 25, label_visibility="collapsed")
    with col_b:
        if st.button("🎲 Guess!"):
            if age == 21:
                st.balloons()
                st.success("🎉 Correct! I'm 21!")
            else:
                hint = "higher" if age < 21 else "lower"
                st.error(f"❌ Try {hint}!")
    st.markdown('</div>', unsafe_allow_html=True)

# Modern Footer
st.markdown("""
<div class="footer">
    <p>© 2025 Kent Dominic Abadiano. All rights reserved.</p>
</div>
""", unsafe_allow_html=True)