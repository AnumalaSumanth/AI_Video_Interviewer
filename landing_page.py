import textwrap

import streamlit as st

from auth import establish_demo_session, is_authenticated
from dashboard_ui import guru_avatar as guru_avatar_src


# Move from the landing page to the real interview application.
def open_dashboard():
    if is_authenticated() or st.session_state.get("is_demo"):
        st.session_state["view"] = "dashboard"
    else:
        st.session_state["view"] = "login"
    st.rerun()


# Open a separate demo session that uses the actual interview application.
def open_demo():
    establish_demo_session()
    st.rerun()


# Render the complete, responsive premium SaaS landing page.
def show_landing_page():
    guru_src = guru_avatar_src()
    st.markdown(textwrap.dedent("""
        <style>
        :root { scroll-behavior: smooth; }
        [data-testid="stHeader"] { display: none; }
        [data-testid="stToolbar"] { display: none; }
        [data-testid="stSidebar"] { display: none; }
        [data-testid="stAppViewContainer"] {
            background: #FFFFFF;
            color: #1E293B;
            font-family: "Segoe UI", "Inter", sans-serif;
            overflow-x: hidden;
        }
        footer { visibility: hidden; }
        .block-container { max-width: 1180px !important; padding: 1rem 2rem 4rem !important; }
        .brand { display:flex; align-items:center; gap:10px; color:#1E293B; text-decoration:none; font-weight:800; white-space:nowrap; }
        .brand-mark { width:38px; height:38px; position:relative; border-radius:11px; background:#2563EB; display:grid; place-items:center; box-shadow:0 8px 18px rgba(37,99,235,.18); }
        .brand-mark:before { content:""; width:15px; height:15px; border:2px solid white; border-radius:50%; }
        .brand-mark:after { content:""; position:absolute; width:7px; height:2px; right:7px; bottom:8px; background:white; transform:rotate(42deg); border-radius:2px; }
        .nav-links { display:flex; flex-wrap:nowrap; justify-content:center; align-items:center; gap:22px; white-space:nowrap; }
        .nav-links a { color:#475569; text-decoration:none; font-size:14px; font-weight:700; white-space:nowrap; }
        .nav-links a:hover { color:#2563EB; }
        .landing-header-rule { height:1px; background:#E2E8F0; margin:18px 0 24px; }
        .hero { min-height:600px; display:grid; align-items:center; }
        .eyebrow { display:inline-flex; border:1px solid #BFDBFE; background:#EFF6FF; color:#2563EB; border-radius:999px; padding:8px 12px; font-size:13px; font-weight:800; }
        .hero h1 { max-width:560px; color:#0F172A; font-size:clamp(44px,4.7vw,64px); line-height:1.04; letter-spacing:-.045em; margin:20px 0 18px; }
        .hero h1 span { color:#2563EB; }
        .hero-copy { max-width:570px; color:#64748B; font-size:17px; line-height:1.7; }
        .value-row { display:flex; flex-wrap:wrap; gap:16px; color:#475569; font-size:13px; font-weight:750; margin-top:18px; }
        .value-row span { white-space:nowrap; }
        .value-row span:before { content:""; display:inline-block; width:7px; height:7px; border-radius:50%; background:#2563EB; margin-right:7px; }
        .hero-buttons { display:flex; flex-wrap:wrap; gap:10px; margin-top:24px; }
        .hero-button { min-height:48px; display:inline-flex; align-items:center; justify-content:center; padding:0 16px; border-radius:8px; text-decoration:none; font-size:14px; font-weight:800; white-space:nowrap; box-sizing:border-box; }
        .hero-button.primary { background:#2563EB; color:white; box-shadow:0 8px 18px rgba(37,99,235,.16); }
        .hero-button.secondary { background:white; color:#1E293B; border:1px solid #E2E8F0; }
        .showcase { min-height:560px; position:relative; overflow:hidden; border:1px solid #DBEAFE; border-radius:22px; background:#F5F9FF; padding:22px; box-shadow:inset 0 1px 0 white; }
        .mock-card { background:white; border:1px solid #E2E8F0; border-radius:14px; box-shadow:0 16px 38px rgba(15,23,42,.09); }
        .mock-card b, .mock-title, .feedback-mini b { color:#1E293B; font-weight:800; }
        .main-card { width:78%; margin:34px auto 0; padding:20px; }
        .mock-top { display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid #EEF2F7; padding-bottom:12px; }
        .guru-title-group { display:flex; align-items:center; gap:8px; }
        .guru-title-avatar { width:36px; height:36px; border:2px solid white; border-radius:50%; object-fit:cover; box-shadow:0 6px 14px rgba(37,99,235,.18); }
        .guru-title-copy { display:flex; flex-direction:column; line-height:1.05; }
        .guru-title-copy small { color:#64748B; font-size:9px; margin-top:3px; }
        .landing-guru-chat-avatar { width:26px; height:26px; flex:none; border:1px solid white; border-radius:50%; object-fit:cover; box-shadow:0 4px 10px rgba(37,99,235,.14); }
        .landing-guru-chat-line { display:flex; align-items:flex-start; gap:7px; }
        .mock-title { color:#1E293B; font-size:14px; font-weight:800; }
        .mock-live { color:#16A34A; background:#F0FDF4; border:1px solid #BBF7D0; border-radius:999px; padding:5px 8px; font-size:10px; font-weight:800; }
        .mock-meta { display:flex; gap:20px; color:#64748B; font-size:12px; margin:14px 0 10px; }
        .mock-question { background:#F8FAFC; border:1px solid #E2E8F0; border-radius:10px; padding:14px; color:#334155; font-size:13px; line-height:1.55; }
        .progress-track { height:7px; background:#E2E8F0; border-radius:999px; margin:14px 0 9px; overflow:hidden; }
        .progress-track i { display:block; width:66%; height:100%; background:#2563EB; border-radius:999px; }
        .answer-preview { height:48px; border:1px solid #E2E8F0; border-radius:9px; padding:9px 11px; color:#94A3B8; font-size:12px; }
        .resume-card { position:absolute; left:16px; bottom:24px; width:185px; padding:14px; }
        .score-card { position:absolute; right:16px; bottom:24px; width:218px; padding:15px; }
        .feedback-mini { position:absolute; right:16px; top:16px; width:178px; padding:12px; }
        .feedback-mini p { margin:7px 0 0; color:#64748B; font-size:10px; line-height:1.45; }
        .mini-row { display:flex; align-items:center; font-size:12px; color:#475569; }
        .pdf-icon { width:34px; height:42px; border-radius:6px; background:#EFF6FF; border:1px solid #BFDBFE; display:grid; place-items:center; color:#2563EB; font-size:10px; font-weight:900; margin-right:10px; }
        .skill-line { display:grid; grid-template-columns:88px 1fr 26px; align-items:center; gap:7px; margin-top:11px; font-size:10px; color:#475569; }
        .skill-line i { height:6px; background:#E2E8F0; border-radius:999px; overflow:hidden; }
        .skill-line i:before { content:""; display:block; height:100%; background:#3B82F6; border-radius:999px; width:var(--score); }
        .value-strip { display:grid; grid-template-columns:repeat(4,1fr); border:1px solid #DBEAFE; border-radius:14px; background:#F8FAFC; margin:0 0 18px; }
        .strip-item { display:flex; align-items:center; gap:12px; min-height:104px; padding:20px; border-right:1px solid #E2E8F0; }
        .strip-item:last-child { border-right:none; }
        .strip-icon { width:42px; height:42px; flex:none; border-radius:10px; display:grid; place-items:center; color:#2563EB; background:#EFF6FF; border:1px solid #DBEAFE; font-size:12px; font-weight:900; }
        .strip-item strong { display:block; color:#1E293B; font-size:13px; }
        .strip-item span { display:block; color:#64748B; font-size:11px; line-height:1.45; margin-top:4px; }
        .section { padding:88px 0; scroll-margin-top:20px; }
        .section-soft { background:#F8FAFC; margin-left:calc(50% - 50vw); margin-right:calc(50% - 50vw); padding-left:calc(50vw - 590px); padding-right:calc(50vw - 590px); }
        .section-head { max-width:720px; margin:0 auto 42px; text-align:center; }
        .section-head h2 { color:#0F172A; font-size:clamp(34px,4vw,46px); line-height:1.12; letter-spacing:-.035em; margin:0 0 14px; }
        .section-head p { color:#64748B; font-size:17px; line-height:1.7; margin:0; }
        .feature-featured { display:grid; grid-template-columns:1.05fr .95fr; gap:20px; margin-bottom:20px; }
        .feature-panel { border:1px solid #E2E8F0; border-radius:16px; background:white; overflow:hidden; }
        .feature-copy { padding:28px; }
        .feature-copy h3 { margin:10px 0 8px; color:#1E293B; font-size:21px; }
        .feature-copy p { margin:0; color:#64748B; line-height:1.65; }
        .feature-label { color:#2563EB; font-size:12px; font-weight:850; }
        .resume-analysis { background:#F8FAFC; border-top:1px solid #E2E8F0; display:grid; grid-template-columns:.78fr 1.22fr; min-height:240px; }
        .analysis-file { margin:24px 12px 24px 24px; border:1px solid #DBEAFE; border-radius:12px; background:white; display:grid; place-items:center; text-align:center; color:#475569; font-size:12px; }
        .analysis-file strong { display:block; color:#2563EB; margin-top:8px; }
        .analysis-data { padding:24px 24px 24px 10px; }
        .data-row { display:flex; justify-content:space-between; gap:12px; align-items:center; border-bottom:1px solid #E2E8F0; padding:10px 0; color:#64748B; font-size:12px; }
        .data-row:last-child { border-bottom:none; }
        .data-row b { color:#1E293B; }
        .mode-mini-grid { display:grid; grid-template-columns:1fr 1fr; gap:10px; padding:0 24px 24px; }
        .mini-interface { min-height:150px; border:1px solid #DBEAFE; border-radius:12px; background:#F8FAFC; padding:12px; }
        .mini-interface-title { font-size:11px; font-weight:800; color:#1E293B; }
        .mini-video { height:78px; margin-top:10px; border-radius:8px; background:linear-gradient(145deg,#DBEAFE,#EFF6FF); display:grid; place-items:center; color:#2563EB; font-size:11px; font-weight:800; }
        .mini-chat { height:78px; margin-top:10px; display:flex; flex-direction:column; justify-content:flex-end; gap:6px; }
        .mini-bubble { border-radius:7px; padding:7px; font-size:9px; line-height:1.35; background:#EFF6FF; color:#334155; }
        .mini-bubble.user { background:#2563EB; color:white; align-self:flex-end; }
        .score-feature { display:grid; grid-template-columns:.85fr 1.15fr; }
        .score-feature > div { padding:24px; }
        .score-feature > div:first-child { border-right:1px solid #E2E8F0; }
        .score-feature .score-number { color:#2563EB; font-size:42px; font-weight:900; letter-spacing:-.04em; }
        .feedback-row { display:flex; gap:8px; align-items:flex-start; border-bottom:1px solid #E2E8F0; padding:9px 0; color:#64748B; font-size:11px; }
        .feedback-dot { width:8px; height:8px; flex:none; border-radius:50%; background:#2563EB; margin-top:4px; }
        .steps-grid { display:grid; grid-template-columns:repeat(4,1fr); position:relative; }
        .steps-grid:before { content:""; position:absolute; left:9%; right:9%; top:21px; height:2px; background:#BFDBFE; }
        .step { position:relative; padding:0 14px; text-align:center; }
        .step-number { width:44px; height:44px; border-radius:50%; margin:0 auto 18px; background:#2563EB; color:white; display:grid; place-items:center; font-size:12px; font-weight:900; border:6px solid #EFF6FF; box-sizing:content-box; }
        .step-preview { height:154px; border:1px solid #D7E3F3; border-radius:12px; background:white; padding:14px; margin-bottom:16px; box-shadow:0 10px 26px rgba(15,23,42,.05); text-align:left; }
        .step h3 { margin:0 0 8px; color:#1E293B; font-size:16px; }
        .step p { margin:0; color:#64748B; font-size:13px; line-height:1.65; }
        .mode-showcase { display:grid; grid-template-columns:1fr 1fr; gap:22px; }
        .mode-card { border:1px solid #E2E8F0; border-radius:16px; background:white; padding:26px; }
        .mode-card h3 { margin:0 0 8px; color:#1E293B; font-size:24px; }
        .mode-card > p { min-height:52px; margin:0 0 18px; color:#64748B; line-height:1.65; }
        .mode-preview { height:230px; border:1px solid #DBEAFE; border-radius:12px; background:#F8FAFC; padding:14px; }
        .video-preview { display:grid; grid-template-columns:1fr 150px; gap:10px; height:180px; }
        .candidate-frame { border:1px solid #BFDBFE; border-radius:10px; background:#DBEAFE; display:grid; place-items:center; color:#2563EB; font-weight:850; font-size:12px; }
        .ai-frame { border:1px solid #DBEAFE; border-radius:10px; background:#EFF6FF; display:grid; place-items:center; color:#2563EB; font-size:11px; font-weight:850; }
        .chat-preview { height:180px; display:flex; flex-direction:column; justify-content:center; gap:10px; }
        .chat-ai,.chat-user { max-width:82%; border-radius:10px; padding:10px; font-size:12px; line-height:1.45; }
        .chat-ai { background:#EFF6FF; border:1px solid #DBEAFE; color:#334155; }
        .chat-user { background:#2563EB; color:white; align-self:flex-end; }
        .mode-card ul { list-style:none; padding:0; margin:20px 0 22px; color:#475569; font-size:13px; }
        .mode-card li { margin:9px 0; }
        .mode-card li:before { content:"✓"; color:#16A34A; font-weight:900; margin-right:8px; }
        .score-layout { display:grid; grid-template-columns:1.08fr .92fr; gap:22px; }
        .score-main,.feedback-main { border:1px solid #E2E8F0; border-radius:16px; background:white; padding:28px; box-shadow:0 18px 38px rgba(15,23,42,.06); }
        .score-top { display:flex; justify-content:space-between; align-items:center; margin-bottom:18px; }
        .score-number { color:#2563EB; font-size:50px; font-weight:900; letter-spacing:-.04em; }
        .metric-row { display:grid; grid-template-columns:130px 1fr 38px; gap:12px; align-items:center; margin:16px 0; color:#475569; font-size:12px; }
        .metric-row i { height:8px; background:#E2E8F0; border-radius:999px; overflow:hidden; }
        .metric-row i:before { content:""; display:block; height:100%; width:var(--score); background:#2563EB; border-radius:999px; }
        .feedback-box { border-left:3px solid #BFDBFE; background:#F8FAFC; border-radius:0 8px 8px 0; padding:10px 13px; margin:10px 0; }
        .feedback-box h4 { margin:0 0 4px; color:#1E293B; font-size:12px; }
        .feedback-box p { margin:0; color:#64748B; font-size:11px; line-height:1.55; }
        .score-details { display:grid; grid-template-columns:1fr 1.4fr; gap:18px; margin-top:18px; }
        .detail-card { border:1px solid #E2E8F0; border-radius:12px; background:white; padding:18px; }
        .detail-card h3 { margin:0 0 10px; color:#1E293B; font-size:15px; }
        .tag-row { display:flex; flex-wrap:wrap; gap:7px; }
        .tag { background:#EFF6FF; color:#2563EB; border:1px solid #DBEAFE; border-radius:999px; padding:7px 9px; font-size:11px; font-weight:700; }
        .project-card { border:1px solid #E2E8F0; border-radius:9px; background:#F8FAFC; padding:12px; color:#64748B; font-size:11px; line-height:1.55; }
        .project-card strong { display:block; color:#1E293B; margin-bottom:4px; }
        .preview-note { text-align:center; color:#94A3B8; font-size:12px; margin:12px 0 24px; }
        .benefit-grid { display:grid; grid-template-columns:repeat(4,1fr); gap:14px; }
        .benefit { border-top:2px solid #BFDBFE; padding-top:14px; color:#475569; font-size:13px; font-weight:700; line-height:1.5; }
        .audience-grid { display:grid; grid-template-columns:repeat(3,1fr); gap:18px; }
        .audience-card { border:1px solid #E2E8F0; border-radius:14px; background:white; padding:24px; position:relative; }
        .audience-card:before { content:""; display:block; width:42px; height:4px; border-radius:999px; background:#2563EB; margin-bottom:18px; }
        .audience-card h3 { margin:0 0 8px; color:#1E293B; font-size:18px; }
        .audience-card p { margin:0; color:#64748B; line-height:1.65; font-size:14px; }
        .closing { margin:24px 0 66px; padding:64px 48px; border-radius:18px; text-align:center; background:#0F172A; color:white; position:relative; overflow:hidden; }
        .closing:after { content:""; position:absolute; width:300px; height:300px; border-radius:50%; background:rgba(59,130,246,.12); right:-150px; bottom:-210px; }
        .closing h2 { position:relative; z-index:1; margin:0 0 12px; font-size:clamp(36px,4vw,52px); line-height:1.08; letter-spacing:-.035em; }
        .closing p { position:relative; z-index:1; max-width:650px; margin:0 auto 26px; color:#CBD5E1; font-size:17px; line-height:1.7; }
        .landing-footer { border-top:1px solid #E2E8F0; padding:38px 0 18px; color:#64748B; }
        .footer-top { display:flex; justify-content:space-between; gap:30px; }
        .footer-top p { max-width:360px; margin:12px 0 0; color:#64748B; font-size:14px; line-height:1.65; }
        .footer-links { display:flex; flex-wrap:wrap; justify-content:flex-end; gap:18px; }
        .footer-links a { color:#64748B; text-decoration:none; font-size:13px; font-weight:700; }
        .footer-bottom { margin-top:30px; border-top:1px solid #F1F5F9; padding-top:18px; text-align:center; font-size:12px; }
        .stButton>button { min-height:42px; padding:0 18px; border-radius:8px !important; font-size:14px; font-weight:800; white-space:nowrap; }
        @media (max-width:900px) {
            .block-container { padding:1rem 1rem 3rem !important; }
            .nav-links { display:none; }
            .hero h1 { font-size:52px; }
            .showcase { min-height:480px; }
            .value-strip { grid-template-columns:1fr 1fr; }
            .strip-item:nth-child(2) { border-right:none; }
            .strip-item:nth-child(-n+2) { border-bottom:1px solid #E2E8F0; }
            .section { padding:70px 0; }
            .section-soft { padding-left:20px; padding-right:20px; }
            .feature-featured,.score-layout { grid-template-columns:1fr; }
            .steps-grid { grid-template-columns:1fr 1fr; gap:30px 10px; }
            .steps-grid:before { display:none; }
            .mode-showcase,.audience-grid { grid-template-columns:1fr; }
            .benefit-grid { grid-template-columns:1fr 1fr; }
        }
        @media (max-width:620px) {
            .hero h1 { font-size:40px; }
            .hero-copy { font-size:16px; }
            .hero-buttons { flex-direction:column; }
            .hero-button { width:100%; }
            .value-row { flex-direction:column; gap:8px; }
            .showcase { min-height:430px; padding:12px; }
            .main-card { width:94%; margin-top:14px; padding:14px; }
            .feedback-mini { display:none; }
            .resume-card { left:4px; bottom:18px; width:150px; }
            .score-card { right:4px; bottom:4px; width:190px; }
            .value-strip { grid-template-columns:1fr; }
            .strip-item { border-right:none; border-bottom:1px solid #E2E8F0; }
            .strip-item:last-child { border-bottom:none; }
            .resume-analysis,.score-feature,.score-details { grid-template-columns:1fr; }
            .score-feature > div:first-child { border-right:none; border-bottom:1px solid #E2E8F0; }
            .mode-mini-grid { grid-template-columns:1fr; }
            .steps-grid,.benefit-grid { grid-template-columns:1fr; }
            .mode-showcase { grid-template-columns:1fr; }
            .video-preview { grid-template-columns:1fr 100px; }
            .metric-row { grid-template-columns:100px 1fr 28px; }
            .footer-top { flex-direction:column; }
            .footer-links { justify-content:flex-start; }
            .closing { padding:48px 20px; }
        }
        </style>
    """), unsafe_allow_html=True)

    left, center, right = st.columns([1.3, 2.4, 2.3], gap="large", vertical_alignment="center")
    with left:
        st.markdown(textwrap.dedent("""
            <a class="brand" href="#home">
                <span class="brand-mark"></span>
                <span>AI Interviewer</span>
            </a>
        """), unsafe_allow_html=True)
    with center:
        st.markdown(textwrap.dedent("""
            <nav class="nav-links">
                <a href="#home">Home</a>
                <a href="#how-it-works">How It Works</a>
                <a href="#features">Features</a>
                <a href="#interview-modes">Interview Modes</a>
                <a href="#scorecard">Scorecard</a>
            </nav>
        """), unsafe_allow_html=True)
    with right:
        if is_authenticated() or st.session_state.get("is_demo"):
            if st.button("Go to Dashboard →", type="primary", key="landing_header"):
                open_dashboard()
        else:
            nav_columns = st.columns(3)
            with nav_columns[0]:
                if st.button("Log In", key="landing_login"):
                    st.session_state["view"] = "login"
                    st.rerun()
            with nav_columns[1]:
                if st.button("Sign Up", key="landing_signup"):
                    st.session_state["view"] = "signup"
                    st.rerun()
            with nav_columns[2]:
                if st.button("Try Demo →", type="primary", key="landing_header_demo"):
                    open_demo()

    st.markdown('<div class="landing-header-rule"></div>', unsafe_allow_html=True)

    hero_left, hero_right = st.columns([0.88, 1.12], gap="large", vertical_alignment="center")
    with hero_left:
        st.markdown(textwrap.dedent("""
            <div id="home"></div>
            <span class="eyebrow">AI-Powered Interview Preparation</span>
            <h1>Practice Smarter.<br><span>Interview With Confidence.</span></h1>
            <p class="hero-copy">Turn your resume into a personalized interview experience. Practice with AI, understand your strengths, discover missing skills, and get a clear plan to improve before your next opportunity.</p>
            <div class="value-row">
                <span>Resume-Based Questions</span>
                <span>Video or Text Interviews</span>
                <span>Personalized Feedback</span>
            </div>
        """), unsafe_allow_html=True)
        hero_actions = st.columns(3)
        with hero_actions[0]:
            if st.button("Start Mock Interview →", type="primary", key="landing_hero"):
                open_dashboard()
        with hero_actions[1]:
            if st.button("Try Demo →", type="secondary", key="landing_hero_demo"):
                open_demo()
        with hero_actions[2]:
            st.markdown(textwrap.dedent("""
                <a class="hero-button secondary" href="#how-it-works">Explore How It Works</a>
            """), unsafe_allow_html=True)
    with hero_right:
        st.markdown(textwrap.dedent(f"""
            <div class="showcase">
                <div class="mock-card feedback-mini">
                    <b>Feedback Preview</b>
                    <p>Clear strengths and practical areas to improve.</p>
                </div>
                <div class="mock-card main-card">
                    <div class="mock-top">
                        <div class="guru-title-group"><img class="guru-title-avatar" src="{guru_src}" width="36" height="36" alt="Guru, your AI interviewer" style="object-fit:cover;"><div class="guru-title-copy"><div class="mock-title">AI Mock Interview</div><small>Guru</small></div></div>
                        <div class="mock-live">PRACTICE</div>
                    </div>
                    <div class="mock-meta">
                        <span><b>Python Developer</b></span>
                        <span>Question <b>03</b></span>
                    </div>
                    <div class="mock-question"><b>How would you structure a Python API that processes large datasets reliably?</b></div>
                    <div class="progress-track"><i></i></div>
                    <div class="answer-preview">Candidate answer area</div>
                </div>
                <div class="mock-card resume-card">
                    <div class="mini-row">
                        <div class="pdf-icon">PDF</div>
                        <div><b>Resume Uploaded</b><br><span style="color:#94A3B8">resume.pdf</span></div>
                    </div>
                </div>
                <div class="mock-card score-card">
                    <div style="color:#1E293B;font-size:12px;font-weight:800;">Interview Performance</div>
                    <div class="skill-line"><span>Technical Skills</span><i style="--score:86%"></i><b>86%</b></div>
                    <div class="skill-line"><span>Communication</span><i style="--score:78%"></i><b>78%</b></div>
                    <div class="skill-line"><span>Problem Solving</span><i style="--score:82%"></i><b>82%</b></div>
                </div>
            </div>
        """), unsafe_allow_html=True)

    st.markdown(textwrap.dedent(f"""
        <div class="value-strip">
            <div class="strip-item"><div class="strip-icon">RP</div><div><strong>Resume-Based Personalization</strong><span>Questions shaped by your profile</span></div></div>
            <div class="strip-item"><div class="strip-icon">5M</div><div><strong>Focused 5-Minute Practice</strong><span>A concise, realistic session</span></div></div>
            <div class="strip-item"><div class="strip-icon">VT</div><div><strong>Video &amp; Text Modes</strong><span>Practice the way you prefer</span></div></div>
            <div class="strip-item"><div class="strip-icon">AI</div><div><strong>Detailed AI Scorecard</strong><span>Actionable answer feedback</span></div></div>
        </div>

        <section class="section" id="features">
            <div class="section-head">
                <h2>Everything You Need to Prepare With Confidence.</h2>
                <p>Practice, evaluate, and improve through a personalized AI interview experience.</p>
            </div>
            <div class="feature-featured">
                <article class="feature-panel">
                    <div class="feature-copy">
                        <span class="feature-label">01 / RESUME ANALYSIS</span>
                        <h3>Resume-Based Interview Preparation</h3>
                        <p>Your resume becomes the foundation of your interview. Practice questions based on your skills, experience, projects, and target role.</p>
                    </div>
                    <div class="resume-analysis">
                        <div class="analysis-file">PDF DOCUMENT<strong>Resume Uploaded</strong></div>
                        <div class="analysis-data">
                            <div class="data-row"><span>Skills detected</span><b>Python, SQL</b></div>
                            <div class="data-row"><span>Target role</span><b>Python Developer</b></div>
                            <div class="data-row"><span>Interview questions</span><b>3 prepared</b></div>
                        </div>
                    </div>
                </article>
                <article class="feature-panel">
                    <div class="feature-copy">
                        <span class="feature-label">02 / PRACTICE FORMAT</span>
                        <h3>Video and Text Interview Practice</h3>
                        <p>Choose the format that fits your preparation style and experience a focused mock interview.</p>
                    </div>
                    <div class="mode-mini-grid">
                        <div class="mini-interface"><div class="mini-interface-title">Video Interview</div><div class="mini-video">Candidate + AI</div></div>
                        <div class="mini-interface"><div class="mini-interface-title">Text Interview</div><div class="mini-chat"><div class="landing-guru-chat-line"><img class="landing-guru-chat-avatar" src="{guru_src}" width="26" height="26" alt="Guru, your AI interviewer" style="object-fit:cover;"><div class="mini-bubble"><b>Guru</b><br>Explain your Python project.</div></div><div class="mini-bubble user">I built an API...</div></div></div>
                    </div>
                </article>
            </div>
            <article class="feature-panel score-feature">
                <div>
                    <span class="feature-label">03 / PERFORMANCE</span>
                    <h3 style="margin:12px 0 8px;color:#1E293B;">Intelligent Performance Feedback</h3>
                    <p style="margin:0;color:#64748B;font-size:14px;line-height:1.65;">Understand your strengths, improve individual answers, and discover skills you need to strengthen.</p>
                    <div class="score-number" style="margin-top:16px;">72<span style="font-size:14px;color:#94A3B8;"> / 100</span></div>
                </div>
                <div>
                    <div class="feedback-row"><span class="feedback-dot"></span><b>Strengths</b><span>Clear project explanation</span></div>
                    <div class="feedback-row"><span class="feedback-dot"></span><b>Improve</b><span>Add measurable results</span></div>
                    <div class="feedback-row"><span class="feedback-dot"></span><b>Next skill</b><span>API Development</span></div>
                </div>
            </article>
        </section>

        <section class="section section-soft" id="how-it-works">
            <div class="section-head">
                <h2>Your Interview Preparation Journey.</h2>
                <p>From uploading your resume to discovering your next learning goal, everything happens in one focused experience.</p>
            </div>
            <div class="steps-grid">
                <article class="step">
                    <div class="step-number">01</div>
                    <div class="step-preview"><b style="font-size:12px;">Resume setup</b><div style="margin-top:18px;border:1px dashed #93C5FD;border-radius:8px;height:78px;display:grid;place-items:center;color:#2563EB;font-size:11px;">resume.pdf</div></div>
                    <h3>Upload Your Resume</h3>
                    <p>Enter your name and target job role, then upload your PDF resume.</p>
                </article>
                <article class="step">
                    <div class="step-number">02</div>
                    <div class="step-preview"><b style="font-size:12px;">Interview format</b><div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:20px;"><div style="border:1px solid #BFDBFE;border-radius:8px;padding:18px 7px;text-align:center;color:#2563EB;font-size:10px;">Video</div><div style="border:1px solid #E2E8F0;border-radius:8px;padding:18px 7px;text-align:center;color:#475569;font-size:10px;">Text</div></div></div>
                    <h3>Choose Your Interview</h3>
                    <p>Select video or text interview mode.</p>
                </article>
                <article class="step">
                    <div class="step-number">03</div>
                    <div class="step-preview"><div style="display:flex;justify-content:space-between;font-size:10px;color:#64748B;"><b>Question 2 of 3</b><span>60%</span></div><div class="progress-track"><i style="width:60%"></i></div><div style="font-size:11px;line-height:1.55;">Explain a project where you solved a difficult technical problem.</div></div>
                    <h3>Practice With AI</h3>
                    <p>Answer personalized interview questions in a focused 5-minute session.</p>
                </article>
                <article class="step">
                    <div class="step-number">04</div>
                    <div class="step-preview"><b style="font-size:12px;">Interview score</b><div style="font-size:34px;font-weight:900;color:#2563EB;margin:12px 0;">72<span style="font-size:11px;color:#94A3B8;"> / 100</span></div><div class="progress-track"><i style="width:72%"></i></div></div>
                    <h3>Review Your Scorecard</h3>
                    <p>Get your overall score, feedback, missing skills, and next project.</p>
                </article>
            </div>
        </section>

        <section class="section" id="interview-modes">
            <div class="section-head"><h2>Two Ways to Practice. One Goal: Better Interviews.</h2></div>
            <div class="mode-showcase">
                <article class="mode-card">
                    <h3>Video Interview</h3>
                    <p>Build confidence for face-to-face and virtual interviews through video-based practice.</p>
                    <div class="mode-preview"><div class="video-preview"><div class="candidate-frame">Candidate Video</div><div class="ai-frame">Guru</div></div><div class="progress-track"><i style="width:64%"></i></div></div>
                    <ul><li>Video interview practice</li><li>Resume-based questions</li><li>Focused interview session</li><li>Personalized feedback</li></ul>
                </article>
                <article class="mode-card">
                    <h3>Text Interview</h3>
                    <p>Practice expressing technical knowledge and experience through a structured AI conversation.</p>
                    <div class="mode-preview"><div class="chat-preview"><div class="landing-guru-chat-line"><img class="landing-guru-chat-avatar" src="{guru_src}" width="26" height="26" alt="Guru, your AI interviewer" style="object-fit:cover;"><div class="chat-ai"><b>Guru</b><br>Explain a project you built.</div></div><div class="chat-user">I created a Python API that...</div></div><div class="progress-track"><i style="width:64%"></i></div></div>
                    <ul><li>Text interview practice</li><li>Personalized questions</li><li>Structured question flow</li><li>Detailed feedback</li></ul>
                </article>
            </div>
        </section>
    """), unsafe_allow_html=True)

    mode_left, mode_right = st.columns(2)
    with mode_left:
        if st.button("Explore Video Interview →", key="landing_video"):
            open_dashboard()
    with mode_right:
        if st.button("Explore Text Interview →", key="landing_text"):
            open_dashboard()

    st.markdown(textwrap.dedent("""
        <section class="section section-soft" id="scorecard">
            <div class="section-head">
                <h2>More Than a Score. A Clear Path to Improvement.</h2>
                <p>Understand your interview performance and discover what to focus on next.</p>
            </div>
            <div class="score-layout">
                <div class="score-main">
                    <div class="score-top"><div><div style="font-size:12px;color:#64748B;font-weight:800;">Overall Interview Score</div><div class="score-number">72 <span style="font-size:14px;color:#94A3B8;">/ 100</span></div></div></div>
                    <div class="metric-row"><span>Technical Knowledge</span><i style="--score:74%"></i><b>74%</b></div>
                    <div class="metric-row"><span>Communication</span><i style="--score:68%"></i><b>68%</b></div>
                    <div class="metric-row"><span>Problem Solving</span><i style="--score:82%"></i><b>82%</b></div>
                </div>
                <div class="feedback-main">
                    <h3 style="margin:0 0 14px;color:#1E293B;">Answer-by-Answer Feedback</h3>
                    <div class="feedback-box"><h4>Strengths</h4><p>You explained the main idea clearly with a relevant project example.</p></div>
                    <div class="feedback-box"><h4>Areas for Improvement</h4><p>Add more detail about trade-offs and measurable outcomes.</p></div>
                    <div class="feedback-box"><h4>How to Strengthen the Answer</h4><p>Structure the response around the problem, approach, result, and lesson.</p></div>
                </div>
            </div>
            <div class="score-details">
                <div class="detail-card"><h3>Missing Skills</h3><div class="tag-row"><span class="tag">Python Fundamentals</span><span class="tag">Problem Solving</span><span class="tag">API Development</span></div></div>
                <div class="detail-card"><h3>Recommended Next Project</h3><div class="project-card"><strong>Build a Resume-Based Job Matching System</strong>A practical project to strengthen Python, API integration, and machine learning skills.</div></div>
            </div>
            <div class="preview-note">Illustrative preview — not real student data or an actual interview result.</div>
            <div class="benefit-grid"><div class="benefit">Understand your answer quality</div><div class="benefit">Identify missing skills</div><div class="benefit">Improve your interview performance</div><div class="benefit">Get a practical next project</div></div>
        </section>

        <section class="section">
            <div class="section-head"><h2>Designed for Your Career Journey.</h2></div>
            <div class="audience-grid">
                <article class="audience-card"><h3>Final-Year Students</h3><p>Prepare for placements and upcoming technical interviews.</p></article>
                <article class="audience-card"><h3>Fresh Graduates</h3><p>Practice explaining your skills, projects, and experience.</p></article>
                <article class="audience-card"><h3>Job Seekers</h3><p>Identify skill gaps and improve your interview confidence.</p></article>
            </div>
        </section>

        <section class="closing">
            <h2>Your Next Interview Could Be Better.</h2>
            <p>Practice today. Discover your strengths. Build the skills you need for your next opportunity.</p>
        </section>
    """), unsafe_allow_html=True)

    closing_left, closing_right = st.columns([1, 1])
    with closing_left:
        if st.button("Go to Dashboard →", type="primary", key="landing_closing"):
            open_dashboard()
    with closing_right:
        st.markdown(textwrap.dedent("""
            <a class="hero-button secondary" href="#how-it-works">Explore How It Works</a>
        """), unsafe_allow_html=True)

    st.markdown(textwrap.dedent("""
        <footer class="landing-footer">
            <div class="footer-top">
                <div><a class="brand" href="#home"><span class="brand-mark"></span><span>AI Interviewer</span></a><p>AI-powered interview practice to help students prepare, improve, and grow.</p></div>
                <div class="footer-links"><a href="#home">Home</a><a href="#how-it-works">How It Works</a><a href="#features">Features</a><a href="#interview-modes">Interview Modes</a><a href="#scorecard">Scorecard</a><a href="#dashboard">Go to Dashboard</a></div>
            </div>
            <div class="footer-bottom">AI Interviewer | Final Year Project</div>
        </footer>
    """), unsafe_allow_html=True)

    if st.button("Go to Dashboard", key="landing_footer_dashboard"):
        open_dashboard()
