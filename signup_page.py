import streamlit as st

from auth import initialize_auth_database, register_user
from login_page import show_auth_styles, show_auth_visual


# Render registration validation and persistent account creation.
def show_signup_page():
    initialize_auth_database()
    show_auth_styles()
    left, right = st.columns([1.05, .95])

    with left:
        show_auth_visual()

    with right:
        st.markdown('<div class="auth-form-wrap">', unsafe_allow_html=True)
        st.title("Create Your Account")
        st.markdown('<p class="subtitle">Start practicing smarter and prepare for your next interview with AI.</p>', unsafe_allow_html=True)

        full_name = st.text_input("Full Name", key="signup_name")
        email = st.text_input("Email Address", key="signup_email")
        password = st.text_input("Password", type="password", key="signup_password")
        confirm_password = st.text_input("Confirm Password", type="password", key="signup_confirm")

        if st.button("Create Account", type="primary", use_container_width=True):
            if not full_name.strip() or not email.strip() or not password or not confirm_password:
                st.error("Please fill in every field.")
            elif password != confirm_password:
                st.error("The passwords do not match.")
            else:
                try:
                    register_user(full_name, email, password)
                    st.session_state["registration_success"] = True
                    st.session_state["view"] = "login"
                    st.rerun()
                except Exception as e:
                    st.error(str(e))

        st.write("Already have an account?")
        if st.button("Log in", use_container_width=True):
            st.session_state["view"] = "login"
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)
