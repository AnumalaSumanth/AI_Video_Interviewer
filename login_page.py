import streamlit as st

from auth import establish_authenticated_session, establish_demo_session, initialize_auth_database, login_user


# Render shared premium styles for the authentication split layout.
def show_auth_styles():
    st.markdown("""
    <style>
    [data-testid="stAppViewContainer"] { background:#F8FAFC; }
    [data-testid="stHeader"] { background:#FFFFFF; border-bottom:1px solid #E2E8F0; }
    [data-testid="stToolbar"], [data-testid="stSidebar"] { display:none; }
    footer { visibility:hidden; }
    .block-container { max-width:1180px !important; padding:2rem 1.5rem 3rem !important; }
    .auth-brand { display:flex; align-items:center; gap:10px; color:#1E293B; font-weight:800; font-size:18px; }
    .auth-mark { width:38px; height:38px; border-radius:11px; background:#2563EB; display:grid; place-items:center; color:white; font-size:16px; }
    .auth-visual { min-height:620px; border-radius:20px; background:#EFF6FF; border:1px solid #DBEAFE; padding:44px; display:flex; flex-direction:column; justify-content:center; }
    .auth-visual h1 { color:#0F172A; font-size:48px; line-height:1.06; letter-spacing:-.04em; margin:18px 0; }
    .auth-visual p { color:#64748B; line-height:1.7; max-width:480px; }
    .auth-preview { margin-top:26px; display:grid; gap:10px; }
    .auth-card { background:white; border:1px solid #E2E8F0; border-radius:12px; padding:14px; box-shadow:0 12px 28px rgba(15,23,42,.06); }
    .auth-card.question { width:88%; }
    .auth-card.resume { width:68%; margin-left:auto; }
    .auth-card.score { width:78%; }
    .auth-form-wrap { background:white; border:1px solid #E2E8F0; border-radius:18px; padding:40px; box-shadow:0 18px 44px rgba(15,23,42,.07); }
    .auth-form-wrap h1 { color:#0F172A; margin:0 0 8px; font-size:38px; }
    .auth-form-wrap .subtitle { color:#64748B; line-height:1.65; margin-bottom:24px; }
    .auth-link { color:#2563EB; background:none; border:none; }
    .stButton>button { min-height:48px; border-radius:8px !important; font-weight:800; }
    @media (max-width:900px) {
      .auth-visual { min-height:auto; padding:32px; }
      .auth-visual h1 { font-size:40px; }
      .auth-form-wrap { margin-top:12px; }
    }
    @media (max-width:620px) {
      .block-container { padding:1rem 0.75rem 2rem !important; }
      .auth-visual { padding:24px; }
      .auth-visual h1 { font-size:34px; }
      .auth-form-wrap { padding:24px 18px; }
    }
    </style>
    """, unsafe_allow_html=True)


# Render the branded side shared by login and registration.
def show_auth_visual():
    st.markdown("""
    <div class="auth-visual">
      <div class="auth-brand"><span class="auth-mark">AI</span><span>AI Interviewer</span></div>
      <h1>Practice Today.<br>Interview With Confidence.</h1>
      <p>Build your interview skills through personalized AI practice, meaningful feedback, and a clear path to improvement.</p>
      <div class="auth-preview">
        <div class="auth-card question"><b style="color:#1E293B;font-size:13px;">Interview Question</b><p style="font-size:12px;color:#64748B;margin:8px 0 0;">Explain a project from your resume.</p></div>
        <div class="auth-card resume"><b style="color:#2563EB;font-size:12px;">Resume Uploaded</b><p style="font-size:11px;color:#64748B;margin:6px 0 0;">Skills and projects detected</p></div>
        <div class="auth-card score"><b style="color:#1E293B;font-size:13px;">Interview Score</b><p style="font-size:22px;color:#2563EB;margin:4px 0 0;font-weight:850;">72 / 100</p></div>
      </div>
    </div>
    """, unsafe_allow_html=True)


# Render login and navigate to the real application after credential verification.
def show_login_page():
    initialize_auth_database()
    show_auth_styles()
    left, right = st.columns([1.05, .95])

    with left:
        show_auth_visual()

    with right:
        st.markdown('<div class="auth-form-wrap">', unsafe_allow_html=True)
        st.title("Welcome Back")
        st.markdown('<p class="subtitle">Continue your interview preparation and build confidence for your next opportunity.</p>', unsafe_allow_html=True)

        if st.session_state.get("registration_success"):
            st.success("Account created successfully. You can now log in.")
            st.session_state["registration_success"] = False

        email = st.text_input("Email Address", key="login_email")
        password = st.text_input("Password", type="password", key="login_password")

        if st.button("Log In", type="primary", use_container_width=True):
            try:
                user = login_user(email, password)
                establish_authenticated_session(user)
                st.rerun()
            except Exception as e:
                st.error(str(e))

        if st.button("Try Demo Without an Account", use_container_width=True):
            establish_demo_session()
            st.rerun()

        st.write("Don't have an account?")
        if st.button("Sign Up", use_container_width=True):
            st.session_state["view"] = "signup"
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)
