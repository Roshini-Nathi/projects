# streamlit_app.py
import streamlit as st
import sqlite3
import requests
from PIL import Image
import geocoder

API_URL = "http://127.0.0.1:8000/predict/"

# ----- DATABASE -----
def create_user_table():
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute('CREATE TABLE IF NOT EXISTS users(username TEXT, password TEXT)')
    conn.commit()
    conn.close()

def add_user(username, password):
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute('INSERT INTO users(username, password) VALUES (?, ?)', (username, password))
    conn.commit()
    conn.close()

def login_user(username, password):
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute('SELECT * FROM users WHERE username = ? AND password = ?', (username, password))
    result = c.fetchone()
    conn.close()
    return result

# ----- APP START -----
def main():
    st.set_page_config(page_title="Smart Waste System", page_icon="♻️")
    st.title("♻️ Smart Waste Classification")

    create_user_table()

    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    if 'show_register' not in st.session_state:
        st.session_state.show_register = True

    if st.session_state.logged_in:
        run_dashboard()
    elif st.session_state.show_register:
        show_register()
    else:
        show_login()

# ----- REGISTER -----
def show_register():
    st.subheader("🔐 Register")
    new_user = st.text_input("New Username")
    new_pass = st.text_input("New Password", type='password')

    if st.button("Register"):
        if new_user and new_pass:
            add_user(new_user, new_pass)
            st.success("🎉 Registration Successful! Please log in.")
            st.session_state.show_register = False  # Go to login
        else:
            st.warning("Fill all fields!")

    if st.button("Go to Login"):
        st.session_state.show_register = False

# ----- LOGIN -----
def show_login():
    st.subheader("🔓 Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type='password')

    if st.button("Login"):
        user = login_user(username, password)
        if user:
            st.success(f"Welcome, {username}!")
            st.session_state.logged_in = True
        else:
            st.error("Invalid credentials!")

    if st.button("Go to Register"):
        st.session_state.show_register = True

# ----- DASHBOARD -----
def run_dashboard():
    st.subheader("📷 Upload Waste Image for Classification")
    uploaded_file = st.file_uploader("Upload Image", type=["jpg", "jpeg", "png"])

    if uploaded_file:
        img = Image.open(uploaded_file)
        st.image(img, caption="Uploaded Image", use_column_width=True)

        files = {"file": uploaded_file.getvalue()}
        with st.spinner("Predicting..."):
            response = requests.post(API_URL, files=files)

        if response.status_code == 200:
            result = response.json()
            st.success(f"🗑️ Predicted: {result['predicted_class'].capitalize()}")
            st.info(f"Confidence: {result['confidence'] * 100:.2f}%")

            g = geocoder.ip('me')
            if g.ok and g.latlng:
                st.map(data={"lat": [g.latlng[0]], "lon": [g.latlng[1]]})
                st.write(f"📍 Location: {g.city}, {g.state}, {g.country}")
            else:
                st.warning("⚠️ Could not fetch your location.")
        else:
            st.error("Prediction failed!")

    st.button("Logout", on_click=lambda: logout())

def logout():
    st.session_state.logged_in = False
    st.session_state.show_register = False

# Run the app
if __name__ == "__main__":
    main()
