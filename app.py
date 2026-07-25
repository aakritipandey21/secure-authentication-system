import streamlit as st
from auth import register_user, login_user , update_username , update_password
import os
from database import*

if not os.path.exists("users.db"):
    import database

st.set_page_config(page_title="Secure Authentication System", layout="wide")

# ---------------- SESSION ---------------- #
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

# ---------------- TITLE ---------------- #
st.title("🔐 Secure Authentication System")

# ---------------- DASHBOARD ---------------- #
if st.session_state.logged_in:

    st.sidebar.title("Navigate")

    page = st.sidebar.selectbox(
        "Choose",
        ["Dashboard", "Profile" , "Change Password"]
    )

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()

    if page == "Dashboard":

        st.title("🏠 Dashboard")

        st.success(f"Welcome, {st.session_state.username}!")

        st.metric("Status", "Online 🟢")

        st.info("You are securely logged in.")

#--------- PROFILE ------------

    elif page == "Profile":
         st.title("👤 User Profile")

         st.image(
        "https://cdn-icons-png.flaticon.com/512/3135/3135715.png",
        width=150,
         )

         st.markdown("---")

         st.write(f"### 👋 Welcome, {st.session_state.username}")

         st.write("### Account Information")

         st.info(f"""
     Username: {st.session_state.username}

     Role: User

     Status: Active 🟢

     Database: SQLite

     Password Security: BCrypt
     """)

    st.markdown("---")

    st.success("✅ Your account is secure.")

    st.markdown("---")
    st.subheader("🔒 Change Password")
    new_password = st.text_input(
         "New Password",
         type="password",
         key="new_password"
  )
    if st.button("Update Password"):
        if len(new_password) < 6:
             st.error("Password must be at least 6 characters.")
        else:
             update_password(st.session_state.username, new_password)
             st.success("✅ Password updated successfully!")
    st.stop()

# ---------------- LOGIN / REGISTER ---------------- #

page = st.radio(
    "Choose",
    ["Register", "Login"],
    horizontal=True
)

# ---------------- REGISTER ---------------- #

if page == "Register":

    st.subheader("User Registration")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Register"):

        if username == "" or password == "":
            st.warning("Please fill all fields!")

        else:
            if register_user(username, password):
                st.success("Registration Successful!")
            else:
                st.error("Username already exists!")

# ---------------- LOGIN ---------------- #

elif page == "Login":

    st.subheader("User Login")

    login_username = st.text_input("Username", key="login_user")
    login_password = st.text_input(
        "Password",
        type="password",
        key="login_pass"
    )

    if st.button("Login"):

        if login_username == "" or login_password == "":
            st.warning("Please fill all fields!")

        else:
            if login_user(login_username, login_password):

                st.session_state.logged_in = True
                st.session_state.username = login_username

                st.success("Login Successful!")
                st.balloons()

                st.rerun()

            else:
                st.error("Invalid username or password!")
