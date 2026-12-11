import html
import os

import streamlit as st
import streamlit.components.v1 as components

from ai_helpers import make_questions, score_interview
from auth import is_authenticated, logout_user
from avatar import create_interviewer, get_conversation_text, get_minutes_left
from dashboard_ui import (
    icon,
    inject_dashboard_css,
    notice,
    render_chat,
    render_progress,
    render_top_bar,
)
from landing_page import show_landing_page
from login_page import show_login_page
from signup_page import show_signup_page
from utils import clean_one_line, read_resume


st.set_page_config(
    page_title="AI Interviewer",
    page_icon=os.path.join(os.path.dirname(__file__), "assets", "favicon.png"),
    layout="centered",
    initial_sidebar_state="collapsed",
)


# Start a fresh in-memory interview when the page opens.
def initialize_session():
    if "view" not in st.session_state:
        st.session_state["view"] = "landing"
    if "step" not in st.session_state:
        st.session_state["step"] = "name"
    if "chat" not in st.session_state:
        st.session_state["chat"] = []
    if "typed" not in st.session_state:
        st.session_state["typed"] = set()
    if "authenticated_user" not in st.session_state:
        st.session_state["authenticated_user"] = None
    if "is_demo" not in st.session_state:
        st.session_state["is_demo"] = False
    if "minutes_left" not in st.session_state:
        st.session_state["minutes_left"] = None
        with st.spinner("Checking free avatar minutes..."):
            try:
                st.session_state["minutes_left"] = get_minutes_left()
            except Exception:
                st.session_state["minutes_left"] = None


# Clear the interview while preserving authentication and demo access.
def start_over():
    interview_keys = [
        "step", "chat", "typed", "name", "role", "resume_text",
        "questions", "mode", "agent_id", "answers", "conversation_text",
        "result", "question_error", "minutes_left",
    ]
    for key in interview_keys:
        st.session_state.pop(key, None)
    st.session_state["view"] = "dashboard"
    st.session_state["step"] = "name"
    st.session_state["chat"] = []
    st.session_state["typed"] = set()
    st.rerun()


# Return to the landing page after logout or exiting demo mode.
def exit_dashboard():
    logout_user()
    st.rerun()


# Render a dashboard title card and the six-stage progress indicator.
def show_dashboard_header(title, subtitle):
    st.markdown(
        f'<div class="dash-header"><h1>{title}</h1><p>{subtitle}</p></div>',
        unsafe_allow_html=True,
    )
    render_progress(st.session_state.get("step", "name"))


# Show the Guru and candidate conversation thread.
def show_chat():
    render_chat(st.session_state["chat"], st.session_state["name"] if "name" in st.session_state else "")


# Show the name screen and save a valid name.
def show_name_screen():
    show_dashboard_header("AI Interviewer", "Your focused, resume-based interview practice")
    greeting = "Hi! I'm Guru, your interviewer today. What's your name?"
    if not any(item["who"] == "assistant" and item["text"] == greeting for item in st.session_state["chat"]):
        st.session_state["chat"].append({"who": "assistant", "text": greeting})

    minutes = st.session_state["minutes_left"]
    if isinstance(minutes, int):
        st.markdown(
            f'<div class="minutes-card">Free avatar minutes left this month: <b>{minutes}</b></div>',
            unsafe_allow_html=True,
        )
        if minutes < 2:
            notice("warning", "The free avatar minutes for this month are used up. You can still practise in Text mode.")
    else:
        st.markdown(
            '<div class="minutes-card">Free avatar minutes left this month: <b>unknown</b></div>',
            unsafe_allow_html=True,
        )

    show_chat()
    name = st.chat_input("Type your name and press Enter")
    if name is not None:
        if not name.strip():
            notice("error", "Please type your name so I know what to call you.")
            return
        name = clean_one_line(name, 40)
        st.session_state["name"] = name
        st.session_state["chat"].append({"who": "user", "text": name})
        st.session_state["step"] = "role"
        st.rerun()


# Show the role screen and save a valid role.
def show_role_screen():
    show_dashboard_header("Choose your role", "Tell Guru what position you are preparing for")
    name = st.session_state["name"]
    prompt = f"Nice to meet you, {name}! Which role are you applying for?"
    if not any(item["who"] == "assistant" and item["text"] == prompt for item in st.session_state["chat"]):
        st.session_state["chat"].append({"who": "assistant", "text": prompt})
    show_chat()
    st.caption("For example: AI Engineer, Software Developer")

    role = st.chat_input("Type the role, for example AI Engineer")
    if role is not None:
        if not role.strip():
            notice("error", "Please type the role you are applying for.")
            return
        role = clean_one_line(role, 60)
        st.session_state["role"] = role
        st.session_state["chat"].append({"who": "user", "text": role})
        st.session_state["step"] = "resume"
        st.rerun()


# Read the resume and then ask Groq for the interview questions.
def continue_resume(uploaded_file):
    try:
        with st.spinner("Reading your resume..."):
            resume_text = read_resume(uploaded_file)
    except Exception as e:
        notice("error", str(e))
        return

    st.session_state["resume_text"] = resume_text
    make_questions_for_resume()


# Retry only the question-writing step after a Groq failure.
def make_questions_for_resume():
    try:
        with st.spinner("Writing your interview questions..."):
            questions = make_questions(
                st.session_state["role"],
                st.session_state["resume_text"],
            )
    except Exception as e:
        st.session_state["question_error"] = str(e)
        st.rerun()

    st.session_state["questions"] = questions
    name = st.session_state["name"]
    ready_message = f"Your 3 questions are ready, {name}."
    if not any(item["who"] == "assistant" and item["text"] == ready_message for item in st.session_state["chat"]):
        st.session_state["chat"].append({"who": "assistant", "text": ready_message})
    st.session_state["step"] = "choose"
    st.rerun()


# Show resume upload and question retry controls.
def show_resume_screen():
    show_dashboard_header("Upload your resume", "Guru will build questions around your experience")
    prompt = "Great. Please upload your resume as a PDF."
    if not any(item["who"] == "assistant" and item["text"] == prompt for item in st.session_state["chat"]):
        st.session_state["chat"].append({"who": "assistant", "text": prompt})
    show_chat()

    uploaded_file = st.file_uploader(
        "Upload your resume (PDF only, up to 5 MB)",
        type=["pdf"],
    )
    if st.button("Continue", disabled=uploaded_file is None):
        continue_resume(uploaded_file)

    if st.session_state.get("question_error"):
        notice("error", st.session_state["question_error"])
        if st.button("Try again"):
            st.session_state["question_error"] = None
            make_questions_for_resume()

    st.markdown(
        '<div class="privacy-note"><b>Privacy</b><br>Your resume text is sent to an AI service to write your questions. '
        "This app does not store it anywhere.</div>",
        unsafe_allow_html=True,
    )


# Create a video interviewer or switch to text-only practice.
def show_choose_screen():
    show_dashboard_header("Choose your interview", "Select the format that feels right for you")
    prompt = "How would you like to take the interview?"
    if not any(item["who"] == "assistant" and item["text"] == prompt for item in st.session_state["chat"]):
        st.session_state["chat"].append({"who": "assistant", "text": prompt})
    show_chat()

    video_column, text_column = st.columns(2)
    minutes = st.session_state["minutes_left"]
    video_disabled = isinstance(minutes, int) and minutes < 2

    with video_column:
        st.markdown(
            f'<div class="mode-choice"><div class="choice-icon">{icon("video")}</div>'
            '<h3>Video interview</h3></div>',
            unsafe_allow_html=True,
        )
        if st.button("Start video interview", type="primary", disabled=video_disabled):
            start_video_interview()
        st.caption("Uses up to 2 free avatar minutes. Allow your microphone when the browser asks.")
        if video_disabled:
            notice("warning", "The free avatar minutes for this month are used up. You can still practise in Text mode.")

    with text_column:
        st.markdown(
            f'<div class="mode-choice"><div class="choice-icon">{icon("edit")}</div>'
            '<h3>Text interview</h3></div>',
            unsafe_allow_html=True,
        )
        if st.button("Use text mode"):
            st.session_state["mode"] = "text"
            st.session_state["step"] = "text"
            st.rerun()
        st.caption("Same 3 questions, but you type your answers.")


# Create an agent and move to the embedded video screen.
def start_video_interview():
    try:
        with st.spinner("Getting your video interviewer ready..."):
            agent_id = create_interviewer(
                st.session_state["name"],
                st.session_state["role"],
                st.session_state["questions"],
            )
    except Exception as e:
        notice("error", str(e))
        return

    st.session_state["agent_id"] = agent_id
    st.session_state["mode"] = "video"
    st.session_state["step"] = "video"
    st.rerun()


# Embed Beyond Presence and let the candidate finish manually.
def show_video_screen():
    show_dashboard_header(f"Your interview, {st.session_state['name']}", "Guru · Interviewer")
    st.markdown(
        '<div class="instruction-card">Allow your microphone when your browser asks. The interviewer will greet you '
        "and ask 3 short questions, one at a time. Speak your answer, then wait for the next question. The interview "
        "lasts about 90 seconds and ends by itself after at most 2 minutes.</div>",
        unsafe_allow_html=True,
    )
    agent_id = st.session_state["agent_id"]
    frame = (
        f'<iframe src="https://bey.chat/{agent_id}" '
        'allow="camera; microphone; fullscreen" allowfullscreen '
        'style="width:100%; height:600px; border:none; border-radius:12px;"></iframe>'
    )
    components.html(frame, height=620)
    st.link_button(
        "Video not showing? Open it in a new tab",
        f"https://bey.chat/{agent_id}",
    )
    if st.button("I finished the interview", type="primary"):
        st.session_state["step"] = "scoring"
        st.rerun()


# Collect three text answers and require at least one.
def show_text_screen():
    role = st.session_state["role"]
    show_dashboard_header(f"Text interview for {role}", "Answer each question in a few sentences")

    answers = []
    for index, question in enumerate(st.session_state["questions"]):
        safe_question = html.escape(str(question))
        st.markdown(
            f'<div class="question-card"><div class="question-number">{index + 1}</div>'
            f'<div><span>Question {index + 1} of 3</span><h3>{safe_question}</h3></div></div>',
            unsafe_allow_html=True,
        )
        answer = st.text_area(
            "Type your answer here",
            height=150,
            key=f"answer_{index}",
            label_visibility="collapsed",
        )
        answers.append(answer)

    if st.button("Submit my answers", type="primary"):
        if not any(answer.strip() for answer in answers):
            notice("error", "Please answer at least one question before submitting.")
            return
        st.session_state["answers"] = answers
        st.session_state["step"] = "scoring"
        st.rerun()


# Build the text prompt for text-mode scoring.
def make_text_conversation():
    lines = []
    for index, question in enumerate(st.session_state["questions"]):
        answer = st.session_state["answers"][index]
        lines.append(f"Question {index + 1}: {question} Answer {index + 1}: {answer}")
    return "\n".join(lines)


# Fetch a video transcript or use typed answers before scoring.
def show_scoring_screen():
    show_dashboard_header("Preparing your scorecard", "Guru is gathering the interview results")
    conversation_text = st.session_state.get("conversation_text")
    if st.session_state["mode"] == "video" and not conversation_text:
        try:
            with st.spinner("Collecting what was said in your interview..."):
                conversation_text = get_conversation_text(st.session_state["agent_id"])
            st.session_state["conversation_text"] = conversation_text
        except Exception as e:
            show_scoring_error(str(e))
            return
    elif st.session_state["mode"] == "text":
        conversation_text = make_text_conversation()

    try:
        with st.spinner("Scoring your answers..."):
            result = score_interview(
                st.session_state["role"],
                st.session_state["resume_text"],
                st.session_state["questions"],
                conversation_text,
            )
    except Exception as e:
        show_scoring_error(str(e))
        return

    st.session_state["result"] = result
    st.session_state["step"] = "scorecard"
    st.rerun()


# Show the transcript or scoring error with the allowed follow-up actions.
def show_scoring_error(message):
    notice("error", message)
    if message.startswith("I didn't hear any answers"):
        if st.button("Try the video interview again"):
            st.session_state["step"] = "choose"
            st.rerun()
    else:
        if st.button("Try again"):
            st.rerun()
    if st.button("Use text mode"):
        st.session_state["mode"] = "text"
        st.session_state["step"] = "text"
        st.rerun()


# Escape HTML in questions and AI feedback before rendering tags and expanded sections.
def show_scorecard_screen():
    import html

    result = st.session_state["result"]
    show_dashboard_header("Your interview scorecard", f"{st.session_state['name']} · {st.session_state['role']}")

    left, right = st.columns(2)
    with left:
        st.metric("Interview score", f"{result['interview_score']} / 100")
    with right:
        st.metric("Resume fit for this role", f"{result['resume_fit_percent']}%")

    st.subheader("How you did, question by question")
    for index, answer in enumerate(result["answers"]):
        question = st.session_state["questions"][index]
        with st.expander(f"Q{index + 1}: {html.escape(question)}  ·  {answer['score']}/10"):
            st.markdown("<b>What you said:</b>", unsafe_allow_html=True)
            st.write(answer["summary"])
            st.markdown("<b>What was missing:</b>", unsafe_allow_html=True)
            if answer["missing"]:
                for point in answer["missing"]:
                    st.write(f"- {point}")
            else:
                st.write("Nothing important was missing.")

    st.subheader("Skills missing from your resume")
    tags = "".join(
        f'<span class="skill-tag">{html.escape(str(skill))}</span>'
        for skill in result["missing_skills"]
    )
    st.markdown(f'<div class="skill-tags">{tags}</div>', unsafe_allow_html=True)

    st.subheader("One project to add to your resume")
    notice("info", result["project_idea"], "lightbulb")

    if st.button("Start a new interview", type="primary"):
        start_over()


# Dispatch only the selected view while preserving the existing interview screens.
initialize_session()

try:
    if st.session_state["view"] == "landing":
        show_landing_page()
    elif st.session_state["view"] == "login":
        show_login_page()
    elif st.session_state["view"] == "signup":
        show_signup_page()
    else:
        if not is_authenticated() and not st.session_state.get("is_demo"):
            st.session_state["view"] = "login"
            st.rerun()

        inject_dashboard_css()
        render_top_bar(
            start_over_callback=start_over,
            exit_callback=exit_dashboard,
        )

        current_step = st.session_state["step"]
        if current_step == "name":
            show_name_screen()
        elif current_step == "role":
            show_role_screen()
        elif current_step == "resume":
            show_resume_screen()
        elif current_step == "choose":
            show_choose_screen()
        elif current_step == "video":
            show_video_screen()
        elif current_step == "text":
            show_text_screen()
        elif current_step == "scoring":
            show_scoring_screen()
        elif current_step == "scorecard":
            show_scorecard_screen()
        else:
            st.session_state["step"] = "name"
            st.rerun()
except Exception:
    notice("error", "Something went wrong. Please click Start over and try again.")
