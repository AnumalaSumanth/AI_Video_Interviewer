import base64
import html
import os
import random
import textwrap
import time

import streamlit as st


# Return a Lucide/Feather-style SVG icon encoded for use in an image.
def icon(name):
    icons = {
        "video": '<rect x="3" y="6" width="13" height="12" rx="2"/><path d="m16 10 5-3v10l-5-3z"/>',
        "edit": '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
        "file": '<path d="M14 2H6a2 2 0 0 0-2 2v16h16V8z"/><path d="M14 2v6h6"/>',
        "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
        "briefcase": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5h8v2M3 12h18"/>',
        "award": '<circle cx="12" cy="8" r="5"/><path d="m8 12-2 9 6-3 6 3-2-9"/>',
        "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
        "lightbulb": '<path d="M9 18h6"/><path d="M10 22h4"/><path d="M8.5 15.5A7 7 0 1 1 15.5 15.5c-.7.5-1.5 1.4-1.5 2.5h-4c0-1.1-.8-2-1.5-2.5z"/>',
        "layers": '<path d="m12 2 9 5-9 5-9-5z"/><path d="m3 12 9 5 9-5"/><path d="m3 17 9 5 9-5"/>',
        "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
        "check": '<path d="m5 12 4 4L19 6"/>',
        "alert": '<path d="M12 3 2 21h20z"/><path d="M12 9v5M12 18h.01"/>',
        "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7h.01"/>',
    }
    paths = icons.get(name, icons["info"])
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" '
        'viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="1.8" '
        'stroke-linecap="round" stroke-linejoin="round">' + paths + "</svg>"
    )
    encoded = base64.b64encode(svg.encode("utf-8")).decode("ascii")
    return f'<img src="data:image/svg+xml;base64,{encoded}" alt="" style="width:22px;height:22px;">'


# Load a real Guru photo when one exists, otherwise use an embedded illustrated portrait.
def guru_avatar():
    asset_directory = os.path.join(os.path.dirname(__file__), "assets")
    for file_name in ("guru.png", "guru.jpg", "guru.jpeg", "guru.webp"):
        path = os.path.join(asset_directory, file_name)
        if os.path.isfile(path):
            mime = "image/jpeg" if file_name.endswith(("jpg", "jpeg")) else "image/png" if file_name.endswith("png") else "image/webp"
            with open(path, "rb") as image_file:
                encoded = base64.b64encode(image_file.read()).decode("ascii")
            return f"data:{mime};base64,{encoded}"

    svg = textwrap.dedent("""
        <svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">
            <rect width="96" height="96" rx="48" fill="#EFF6FF"/>
            <circle cx="48" cy="36" r="17" fill="#A86F4C"/>
            <path d="M31 34c2-15 31-20 35 1-9-5-23-7-35-1z" fill="#0F172A"/>
            <path d="M20 96c2-22 13-31 28-31s26 9 28 31z" fill="#0F172A"/>
            <path d="M39 69l9 11 9-11 5 27H34z" fill="#2563EB"/>
            <path d="M48 80l-5-11h10z" fill="#F8FAFC"/>
            <circle cx="42" cy="37" r="1.5" fill="#0F172A"/>
            <circle cx="54" cy="37" r="1.5" fill="#0F172A"/>
            <path d="M42 46c4 3 8 3 12 0" fill="none" stroke="#7C3F2D" stroke-width="2" stroke-linecap="round"/>
        </svg>
    """).strip()
    encoded = base64.b64encode(svg.encode("utf-8")).decode("ascii")
    return f"data:image/svg+xml;base64,{encoded}"


# Inject the one CSS block used only after entering the dashboard.
def inject_dashboard_css():
    st.markdown(textwrap.dedent("""
        <style>
        [data-testid="stAppViewContainer"] {
            background: #FFFFFF;
            color: #1E293B;
            font-family: "Segoe UI", "Inter", sans-serif;
            overflow-x: hidden;
        }
        [data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stSidebar"],
        [data-testid="stSidebarNav"], [data-testid="collapsedControl"], footer {
            display: none !important;
        }
        .block-container { max-width: 1180px !important; padding: 1rem 2rem 4rem !important; }
        .dash-topbar { display:grid; grid-template-columns:1fr auto auto; align-items:center; gap:14px; padding:8px 0 16px; border-bottom:1px solid #E2E8F0; margin-bottom:18px; }
        .dash-brand { display:flex; align-items:center; gap:10px; color:#1E293B; font-weight:800; white-space:nowrap; }
        .dash-brand-mark { width:38px; height:38px; position:relative; border-radius:11px; background:#2563EB; box-shadow:0 8px 18px rgba(37,99,235,.16); }
        .dash-brand-mark:before { content:""; position:absolute; width:15px; height:15px; left:9px; top:9px; border:2px solid white; border-radius:50%; }
        .dash-brand-mark:after { content:""; position:absolute; width:7px; height:2px; right:7px; bottom:8px; background:white; transform:rotate(42deg); border-radius:2px; }
        .account-chip { display:flex; align-items:center; gap:8px; min-width:150px; border:1px solid #E2E8F0; background:#F8FAFC; border-radius:999px; padding:7px 12px 7px 7px; }
        .account-avatar { width:34px; height:34px; border-radius:50%; background:#2563EB; color:white; display:grid; place-items:center; font-size:12px; font-weight:800; }
        .account-chip b { display:block; color:#1E293B; font-size:12px; line-height:1.1; }
        .account-chip span { color:#64748B; font-size:10px; }
        .top-actions { display:flex; gap:8px; align-items:center; }
        .dash-header { border:1px solid #DBEAFE; border-radius:16px; background:#F8FAFC; padding:22px 24px 18px; box-shadow:0 10px 24px rgba(15,23,42,.05); margin-bottom:16px; }
        .dash-header h1 { color:#0F172A; font-size:30px; margin:0 0 6px; letter-spacing:-.025em; }
        .dash-header p { color:#64748B; margin:0; }
        .progress-wrap { display:grid; grid-template-columns:repeat(6,1fr); gap:8px; margin:0 0 20px; }
        .progress-step { text-align:center; color:#94A3B8; font-size:11px; }
        .progress-step i { display:block; height:6px; border-radius:999px; background:#E2E8F0; margin-bottom:7px; }
        .progress-step.done i { background:#2563EB; }
        .progress-step.active { color:#2563EB; font-weight:800; }
        .progress-step.active i { background:#2563EB; box-shadow:0 0 0 3px #DBEAFE; }
        .minutes-card { display:inline-block; color:#64748B; background:#F8FAFC; border:1px solid #E2E8F0; border-radius:10px; padding:10px 12px; margin:2px 0 16px; font-size:13px; }
        .minutes-card b { color:#1E293B; }
        .privacy-note,.instruction-card { color:#64748B; background:#F8FAFC; border:1px solid #E2E8F0; border-radius:12px; padding:12px 14px; margin-top:12px; line-height:1.6; }
        .privacy-note b { color:#1E293B; }
        .notice { display:flex; align-items:flex-start; gap:10px; border-radius:12px; border:1px solid; padding:12px 14px; margin:10px 0; color:#1E293B; line-height:1.55; }
        .notice.error { background:#FEF2F2; border-color:#FECACA; color:#991B1B; }
        .notice.warning { background:#FFFBEB; border-color:#FDE68A; color:#92400E; }
        .notice.info { background:#EFF6FF; border-color:#DBEAFE; color:#1E293B; }
        .notice-icon { flex:none; margin-top:1px; }
        .chat-thread { display:flex; flex-direction:column; gap:14px; margin:8px 0 18px; }
        .chat-row { display:flex; align-items:flex-end; gap:9px; max-width:82%; }
        .chat-row.user { align-self:flex-end; flex-direction:row-reverse; }
        .chat-row.assistant { align-self:flex-start; }
        .guru-avatar { width:42px; height:42px; position:relative; flex:none; border-radius:50%; background:#EFF6FF; border:2px solid white; box-shadow:0 4px 12px rgba(15,23,42,.10); object-fit:cover; }
        .guru-status { position:absolute; width:10px; height:10px; right:-1px; bottom:1px; border-radius:50%; background:#22C55E; border:2px solid white; }
        .avatar-wrap { position:relative; flex:none; }
        .candidate-avatar { width:42px; height:42px; border-radius:50%; background:#2563EB; color:white; display:grid; place-items:center; font-size:14px; font-weight:800; box-shadow:0 4px 12px rgba(37,99,235,.18); flex:none; }
        .chat-bubble { border-radius:14px 14px 14px 4px; border:1px solid #DBEAFE; background:#F8FAFC; color:#1E293B; padding:12px 14px; line-height:1.55; box-shadow:0 6px 16px rgba(15,23,42,.05); }
        .chat-row.user .chat-bubble { border-radius:14px 14px 4px 14px; border-color:#2563EB; background:#2563EB; color:white; }
        .chat-name { color:#64748B; font-size:10px; font-weight:800; margin:0 0 4px 2px; }
        .chat-row.user .chat-name { text-align:right; }
        .typing-bubble { display:flex; align-items:center; gap:5px; min-height:44px; }
        .typing-dot { width:6px; height:6px; border-radius:50%; background:#94A3B8; animation:typing 1s infinite ease-in-out; }
        .typing-dot:nth-child(2) { animation-delay:.15s; }
        .typing-dot:nth-child(3) { animation-delay:.30s; }
        @keyframes typing { 0%,80%,100% { transform:translateY(0); opacity:.5; } 40% { transform:translateY(-4px); opacity:1; } }
        .mode-choice { display:flex; align-items:center; gap:10px; margin:4px 0 12px; }
        .choice-icon { width:44px; height:44px; border-radius:11px; border:1px solid #DBEAFE; background:#EFF6FF; display:grid; place-items:center; }
        .mode-choice h3 { margin:0; color:#1E293B; font-size:18px; }
        .question-card { display:flex; align-items:center; gap:14px; border:1px solid #E2E8F0; border-radius:14px; background:white; padding:16px; margin:12px 0 8px; box-shadow:0 8px 20px rgba(15,23,42,.04); }
        .question-number { width:42px; height:42px; flex:none; border-radius:10px; background:#EFF6FF; color:#2563EB; display:grid; place-items:center; font-weight:850; }
        .question-card span { color:#64748B; font-size:11px; font-weight:700; }
        .question-card h3 { color:#1E293B; font-size:16px; margin:3px 0 0; }
        .skill-tags { display:flex; flex-wrap:wrap; gap:8px; }
        .skill-tag { border:1px solid #DBEAFE; background:#EFF6FF; color:#2563EB; border-radius:999px; padding:8px 11px; font-size:12px; font-weight:800; }
        [data-testid="stMetric"] { background:#F8FAFC; border:1px solid #DBEAFE; border-radius:14px; padding:18px; box-shadow:0 8px 20px rgba(15,23,42,.04); }
        [data-testid="stMetricLabel"] { color:#64748B; }
        [data-testid="stMetricValue"] { color:#2563EB; }
        [data-testid="stExpander"] { border:1px solid #E2E8F0; border-radius:12px; background:white; }
        [data-testid="stChatInput"] textarea, [data-testid="stTextArea"] textarea, [data-testid="stFileUploader"] section {
            border-radius:10px !important;
            border-color:#DBEAFE !important;
            background:#FFFFFF !important;
            color:#1E293B !important;
        }
        [data-testid="stChatInput"] textarea::placeholder, [data-testid="stTextArea"] textarea::placeholder { color:#94A3B8; }
        .stButton>button { min-height:44px; border-radius:8px !important; font-weight:800; white-space:nowrap; }
        .stButton>button[kind="primary"], .st-key-top_start_over>button, .st-key-top_logout>button {
            background:#2563EB; color:white; border:1px solid #2563EB;
        }
        .stButton>button[kind="primary"]:hover { background:#1D4ED8; border-color:#1D4ED8; }
        .st-key-top_start_over>button, .st-key-top_logout>button { min-height:38px; padding:0 12px; }
        @media (max-width:640px) {
            .block-container { padding:0.75rem 1rem 3rem !important; }
            .dash-topbar { grid-template-columns:1fr auto; }
            .account-chip { display:none; }
            .top-actions { justify-content:flex-end; }
            .dash-header { padding:18px; }
            .dash-header h1 { font-size:24px; }
            .progress-wrap { gap:4px; }
            .progress-step { font-size:9px; }
            .chat-row { max-width:80%; }
        }
        </style>
    """), unsafe_allow_html=True)


# Render a clear top bar in place of Streamlit's sidebar.
def render_top_bar(start_over_callback, exit_callback):
    st.markdown('<div id="dashboard-top"></div>', unsafe_allow_html=True)
    left, middle, right = st.columns([1.2, 1.4, 1.8], gap="medium", vertical_alignment="center")
    with left:
        st.markdown(
            '<div class="dash-brand"><span class="dash-brand-mark"></span><span>AI Interviewer</span></div>',
            unsafe_allow_html=True,
        )
    with middle:
        if st.session_state.get("is_demo"):
            st.markdown(
                '<div class="account-chip"><span class="account-avatar">D</span>'
                '<div><b>Demo visitor</b><span>Demo mode</span></div></div>',
                unsafe_allow_html=True,
            )
        elif st.session_state.get("authenticated_user"):
            user = st.session_state["authenticated_user"]
            full_name = str(user.get("full_name") or "User")
            initial = full_name.strip()[0].upper() if full_name.strip() else "U"
            st.markdown(
                f'<div class="account-chip"><span class="account-avatar">{html.escape(initial)}</span>'
                f'<div><b>{html.escape(full_name)}</b><span>Signed in</span></div></div>',
                unsafe_allow_html=True,
            )

    with right:
        actions = st.columns([1, 1])
        with actions[0]:
            if st.session_state.get("step") != "name":
                if st.button("Start over", key="top_start_over"):
                    start_over_callback()
        with actions[1]:
            if st.session_state.get("is_demo"):
                if st.button("Exit demo", key="top_logout"):
                    exit_callback()
            elif st.session_state.get("authenticated_user"):
                if st.button("Log out", key="top_logout"):
                    exit_callback()
    st.markdown('<div style="height:1px;background:#E2E8F0;margin:10px 0 18px;"></div>', unsafe_allow_html=True)


# Render all Guru and candidate messages, typing only new Guru messages once.
def render_chat(chat, candidate_name):
    avatar = guru_avatar()
    st.markdown('<div class="chat-thread">', unsafe_allow_html=True)
    typed = st.session_state.setdefault("typed", set())

    for index, item in enumerate(chat):
        safe_text = html.escape(str(item["text"]))
        who = item["who"]
        if who == "assistant":
            key = f"{index}:{item['text']}"
            if key not in typed:
                placeholder = st.empty()
                placeholder.markdown(
                    '<div class="chat-row assistant">'
                    f'<div class="avatar-wrap"><img class="guru-avatar" src="{avatar}" alt="Guru">'
                    '<span class="guru-status"></span></div>'
                    '<div><div class="chat-name">Guru · Interviewer</div>'
                    '<div class="chat-bubble typing-bubble"><span class="typing-dot"></span>'
                    '<span class="typing-dot"></span><span class="typing-dot"></span></div></div></div>',
                    unsafe_allow_html=True,
                )
                time.sleep(random.uniform(1.0, 1.8))
                placeholder.empty()
                typed.add(key)

            st.markdown(
                '<div class="chat-row assistant">'
                f'<div class="avatar-wrap"><img class="guru-avatar" src="{avatar}" alt="Guru">'
                '<span class="guru-status"></span></div>'
                f'<div><div class="chat-name">Guru · Interviewer</div><div class="chat-bubble">{safe_text}</div></div></div>',
                unsafe_allow_html=True,
            )
        else:
            initial = html.escape(candidate_name.strip()[0].upper() if candidate_name.strip() else "C")
            safe_name = html.escape(candidate_name or "Candidate")
            st.markdown(
                '<div class="chat-row user">'
                f'<span class="candidate-avatar">{initial}</span>'
                f'<div><div class="chat-name">{safe_name}</div><div class="chat-bubble">{safe_text}</div></div></div>',
                unsafe_allow_html=True,
            )
    st.markdown("</div>", unsafe_allow_html=True)


# Show a compact red, amber or blue notice instead of default Streamlit alerts.
def notice(kind, message, icon_name=None):
    if kind == "error":
        icon_name = "alert"
        css_kind = "error"
    elif kind == "warning":
        icon_name = "alert"
        css_kind = "warning"
    else:
        icon_name = icon_name or "info"
        css_kind = "info"
    safe_message = html.escape(str(message))
    st.markdown(
        f'<div class="notice {css_kind}"><span class="notice-icon">{icon(icon_name)}</span>'
        f'<span>{safe_message}</span></div>',
        unsafe_allow_html=True,
    )


# Render a six-stage progress bar matched to the current interview step.
def render_progress(step):
    stages = ["Name", "Role", "Resume", "Format", "Interview", "Scorecard"]
    step_index = {
        "name": 0,
        "role": 1,
        "resume": 2,
        "choose": 3,
        "video": 4,
        "text": 4,
        "scoring": 5,
        "scorecard": 5,
    }.get(step, 0)

    parts = []
    for index, label in enumerate(stages):
        css_class = "progress-step"
        if index < step_index:
            css_class += " done"
        elif index == step_index:
            css_class += " active"
        parts.append(f'<div class="{css_class}"><i></i><span>{label}</span></div>')
    st.markdown(
        '<div class="progress-wrap">' + "".join(parts) + "</div>",
        unsafe_allow_html=True,
    )
