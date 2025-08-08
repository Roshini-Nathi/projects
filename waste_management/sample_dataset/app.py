import streamlit as st
import requests
from PIL import Image
from io import BytesIO
from datetime import datetime
import folium
from streamlit_folium import st_folium
import os
import json
import geocoder

# ---------------- File to Store Users ----------------
USER_FILE = "users.json"

def load_users():
    if os.path.exists(USER_FILE):
        with open(USER_FILE, "r") as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(USER_FILE, "w") as f:
        json.dump(users, f)

USERS = load_users()

# ---------------- Session Initialization ----------------
if "page" not in st.session_state:
    st.session_state.page = "register"
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "detections" not in st.session_state:
    st.session_state.detections = []
if "last_result" not in st.session_state:
    st.session_state.last_result = None
if "last_image" not in st.session_state:
    st.session_state.last_image = None

# ---------------- Suggestion System ----------------
def get_suggestion(waste_class):
    suggestions = {
        "plastic": "♻ Dispose in recyclable plastics bin.",
        "organic": "🌱 Compost the organic waste.",
        "hazardous": "☣ Handle with care! Use hazardous waste bins.",
        "paper": "📰 Recycle paper waste.",
        "metal": "🔩 Recycle metals at scrap collection centers.",
        "glass": "🍾 Place glass in glass-recyclable bins.",
        "e-waste": "💻 Dispose at an e-waste recycling center."
    }
    return suggestions.get(waste_class.lower(), "🗑 Dispose in general waste bin.")

# ---------------- Get Location Automatically ----------------
def get_current_location():
    g = geocoder.ip('me')
    if g.ok and g.latlng:
        return g.latlng
    return [0.0, 0.0]

# ---------------- Register Page ----------------
def register_page():
    st.title("📝 Register")
    username = st.text_input("Create a Username")
    password = st.text_input("Create a Password", type="password")

    if st.button("Register"):
        if username in USERS:
            st.warning("⚠ Username already exists. Please log in.")
            st.session_state.page = "login"
        else:
            USERS[username] = password
            save_users(USERS)
            st.success("✅ Registered successfully! Now log in.")
            st.session_state.page = "login"

# ---------------- Login Page ----------------
def login_page():
    st.title("🔐 Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if USERS.get(username) == password:
            st.success("🎉 Login successful!")
            st.session_state.logged_in = True
            st.session_state.page = "dashboard"
        else:
            st.error("❌ Invalid credentials.")

# ---------------- Dashboard ----------------
def dashboard():
    st.title("📊 Smart Waste Management Dashboard")

    st.header("📤 Upload Waste Image")
    uploaded_file = st.file_uploader("Choose an image", type=["jpg", "png", "jpeg"])

    if uploaded_file:
        st.session_state.last_image = uploaded_file.getvalue()
        st.image(Image.open(BytesIO(st.session_state.last_image)), caption="🖼 Uploaded Image", use_container_width=True)

        st.header("🌍 Auto-detecting location...")
        lat, lon = get_current_location()
        st.success(f"📍 Detected Location: Latitude={lat:.4f}, Longitude={lon:.4f}")

        if st.button("🚀 Predict Waste Type"):
            try:
                files = {"file": st.session_state.last_image}
                response = requests.post("http://localhost:8000/predict/", files=files)

                if response.status_code == 200:
                    result = response.json()
                    pred_class = result['class']
                    confidence = result['confidence']

                    st.session_state.last_result = {
                        "class": pred_class,
                        "confidence": confidence,
                        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "latitude": lat,
                        "longitude": lon
                    }

                    st.session_state.detections.append(st.session_state.last_result)
                else:
                    st.error("❌ FastAPI server error. Check backend.")
            except Exception as e:
                st.error(f"🚨 Error: {e}")

    # Show result
    if st.session_state.last_result:
        res = st.session_state.last_result
        st.header("🧠 Prediction Result")
        st.success(f"Predicted: *{res['class'].upper()}* with {res['confidence']:.2f}% confidence")
        st.caption(f"🕒 At: {res['time']} | 📍 Location: ({res['latitude']}, {res['longitude']})")

        st.header("💡 Disposal Suggestion")
        st.info(get_suggestion(res['class']))

    # Show Map
    if st.session_state.detections:
        st.header("🗺 Waste Dump Map")
        latest_detection = st.session_state.detections[-1]
        map_obj = folium.Map(location=[latest_detection['latitude'], latest_detection['longitude']], zoom_start=12)

        for det in st.session_state.detections:
            popup_text = f"{det['class'].title()} ({det['confidence']:.2f}%)<br>{det['time']}"
            folium.Marker(
                location=[det['latitude'], det['longitude']],
                popup=popup_text,
                icon=folium.Icon(color="green", icon="trash", prefix="fa")
            ).add_to(map_obj)

        st_folium(map_obj, width=700, height=500)

# ---------------- Page Router ----------------
if st.session_state.page == "register":
    register_page()
elif st.session_state.page == "login":
    login_page()
elif st.session_state.page == "dashboard" and st.session_state.logged_in:
    dashboard()
else:
    st.warning("⚠ Please register or login to continue.")
