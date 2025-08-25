import streamlit as st
from services.auth import validate_user, register_user

def show_login():
    st.title("🔐 Login / Register Page")

    # Tabs for Login & Register
    tab1, tab2 = st.tabs(["Login", "Register"])

    # ---------------- LOGIN -----------------
    with tab1:
        st.subheader("👤 Username / Password Login")
        username = st.text_input("Enter Username:", key="login_user")
        password = st.text_input("Enter Password:", type="password", key="login_pass")

        if st.button("Login", key="login_btn"):
            if validate_user(username, password):
                st.session_state.logged_in = True
                st.session_state.username = username
                st.success(f"✅ Welcome, {username}!")
                st.rerun()
            else:
                st.error("❌ Invalid username or password")
        

    # ---------------- REGISTER -----------------
    with tab2:
        st.subheader("📝 Create New Account")
        new_username = st.text_input("Choose a Username:", key="reg_user")
        new_password = st.text_input("Choose a Password:", type="password", key="reg_pass")
        confirm_password = st.text_input("Confirm Password:", type="password", key="reg_conf")

        if st.button("Register", key="reg_btn"):
            if new_password != confirm_password:
                st.error("❌ Passwords do not match")
            elif register_user(new_username, new_password):
                st.success("✅ Registration successful! Please login now.")
            else:
                st.error("⚠️ Username already exists")
