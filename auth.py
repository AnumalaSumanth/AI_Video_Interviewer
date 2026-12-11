import os
import re
import sqlite3

import bcrypt
import streamlit as st


# Return the persistent account database beside the application files.
def get_database_path():
    return os.path.join(os.path.dirname(__file__), "users.db")


# Create the accounts table once and every time the app starts.
def initialize_auth_database():
    connection = sqlite3.connect(get_database_path())
    try:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        connection.commit()
    finally:
        connection.close()


# Keep account email addresses consistent before storing or looking them up.
def normalize_email(email):
    return str(email).strip().lower()


# Check whether an email has a normal readable format.
def is_valid_email(email):
    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    return re.match(pattern, normalize_email(email)) is not None


# Apply a clear password rule: at least eight characters, one letter and one number.
def is_valid_password(password):
    if len(password) < 8:
        return False
    if not re.search(r"[A-Za-z]", password):
        return False
    return re.search(r"\d", password) is not None


# Register one account using a salted bcrypt hash and a unique email.
def register_user(full_name, email, password):
    full_name = str(full_name).strip()
    email = normalize_email(email)
    if not full_name or not email or not password:
        raise Exception("Please fill in every field.")
    if not is_valid_email(email):
        raise Exception("Please enter a valid email address.")
    if not is_valid_password(password):
        raise Exception("Use at least 8 characters with a letter and a number.")

    password_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
    connection = sqlite3.connect(get_database_path())
    try:
        connection.execute(
            "INSERT INTO users (full_name, email, password_hash) VALUES (?, ?, ?)",
            (full_name, email, password_hash),
        )
        connection.commit()
    except sqlite3.IntegrityError:
        raise Exception("An account with this email already exists.")
    except Exception:
        raise Exception("Your account could not be created. Please try again.")
    finally:
        connection.close()
    return {"full_name": full_name, "email": email}


# Verify an email and password against the persistent account database.
def login_user(email, password):
    email = normalize_email(email)
    if not email or not password:
        raise Exception("Please enter your email address and password.")

    connection = sqlite3.connect(get_database_path())
    connection.row_factory = sqlite3.Row
    try:
        row = connection.execute(
            "SELECT id, full_name, email, password_hash FROM users WHERE email = ?",
            (email,),
        ).fetchone()
    finally:
        connection.close()

    if row is None:
        raise Exception("The email address or password is incorrect.")
    if not bcrypt.checkpw(password.encode("utf-8"), row["password_hash"].encode("utf-8")):
        raise Exception("The email address or password is incorrect.")
    return {"id": row["id"], "full_name": row["full_name"], "email": row["email"]}


# Add account identity to the normal Streamlit session.
def establish_authenticated_session(user):
    st.session_state["authenticated_user"] = user
    st.session_state["is_demo"] = False
    st.session_state["view"] = "dashboard"


# Add anonymous demo access without creating or selecting an account.
def establish_demo_session():
    st.session_state["authenticated_user"] = None
    st.session_state["is_demo"] = True
    st.session_state["view"] = "dashboard"


# Return true only for a real registered account in the current session.
def is_authenticated():
    return st.session_state.get("authenticated_user") is not None


# Clear login and demo state while keeping the browser page usable.
def logout_user():
    st.session_state["authenticated_user"] = None
    st.session_state["is_demo"] = False
    st.session_state["view"] = "landing"
