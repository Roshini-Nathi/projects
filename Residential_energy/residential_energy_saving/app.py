import streamlit as st
import pandas as pd
import plotly.express as px
import random
import datetime

# -------------------- SIMULATED AI PEOPLE DETECTION --------------------
def detect_people():
    """Simulated AI detection of people."""
    return random.choice([True, False])

# -------------------- UTIL FUNCTIONS --------------------
def calculate_bill(units):
    price_per_unit = 8
    return units * price_per_unit

def predict_future_usage(history):
    last_usage = [u for _, u in history]
    avg_daily = sum(last_usage) / len(last_usage)
    return pd.DataFrame(
        {"Day": list(range(1, 31)), "Usage": [avg_daily + (i % 5) for i in range(30)]}
    ).set_index("Day")

def get_tip_of_the_day():
    tips = [
        "Turn off appliances when not in use.",
        "Use natural light during the day.",
        "Clean AC filters monthly to save energy.",
        "Switch to LED bulbs for efficiency.",
        "Avoid overcooling rooms."
    ]
    return random.choice(tips)

# -------------------- REGISTER PAGE --------------------
def register_page():
    st.title("📝 Register")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Register"):
        if username and password:
            st.session_state.users[username] = password
            st.success("Registration successful! Please login.")
            st.session_state.page = "login"
        else:
            st.error("Please enter both username and password.")

# -------------------- LOGIN PAGE --------------------
def login_page():
    st.title("🔑 Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        if username in st.session_state.users and st.session_state.users[username] == password:
            st.session_state.username = username
            st.session_state.logged_in = True
            st.session_state.page = "dashboard"
        else:
            st.error("Invalid username or password.")

# -------------------- DASHBOARD --------------------
def dashboard_page():
    st.title(f"Welcome, {st.session_state.username}")
    st.subheader("🏠 Residential Energy Saving Dashboard")

    floor = st.selectbox("Select Floor", list(range(1, 4)))
    num_rooms = st.number_input("Enter Number of Rooms on this Floor", min_value=1, max_value=10, step=1)

    st.info("🔍 Detecting people via AI...")
    people_present = detect_people()
    if people_present:
        st.success("✅ People detected: AI turning ON appliances")
    else:
        st.error("❌ No people detected: AI turning OFF appliances")

    appliance_states = []
    room_costs = {}
    for i in range(num_rooms):
        room_number = 100 * floor + (i + 1)
        st.markdown(f"### Floor {floor} - Room {room_number}")

        fan_state = people_present
        ac_state = people_present

        col1, col2 = st.columns(2)
        with col1:
            btn_label = f"Fan: {'ON' if fan_state else 'OFF'}"
            btn_color = "✅" if fan_state else "❌"
            st.button(f"{btn_color} {btn_label}", key=f"fan_btn_{room_number}")
        with col2:
            btn_label = f"AC: {'ON' if ac_state else 'OFF'}"
            btn_color = "✅" if ac_state else "❌"
            st.button(f"{btn_color} {btn_label}", key=f"ac_btn_{room_number}")

        room_units = (2 if fan_state else 0) + (5 if ac_state else 0)
        room_bill = calculate_bill(room_units)
        room_costs[room_number] = room_bill
        appliance_states.append((fan_state, ac_state))

    current_units = sum([(2 if fan else 0) + (5 if ac else 0) for fan, ac in appliance_states])
    bill = calculate_bill(current_units)

    st.metric(label="Current Consumption (Units)", value=current_units)
    st.metric(label="Estimated Current Bill (₹)", value=bill)

    st.subheader("💰 Bill Split Per Room")
    st.write(pd.DataFrame(room_costs.items(), columns=["Room", "Bill (₹)"]).set_index("Room"))

    st.subheader("🌱 Carbon Footprint Savings")
    saved_units = max(0, 50 - current_units)
    carbon_saved = saved_units * 0.82
    st.write(f"Estimated CO₂ reduction: **{carbon_saved:.2f} kg**")

    st.subheader("📅 Weekly & Monthly Savings")
    last_week_bill = random.randint(300, 700)
    savings_week = last_week_bill - bill
    st.write(f"Compared to last week: **₹{savings_week} saved**" if savings_week > 0 else f"Bill increased by ₹{-savings_week}")

    last_month_bill = random.randint(1500, 2500)
    predicted_month_bill = bill * 30 / 7
    savings_month = last_month_bill - predicted_month_bill
    st.write(f"Compared to last month: **₹{savings_month:.2f} saved**" if savings_month > 0 else f"Bill increased by ₹{-savings_month:.2f}")

    st.subheader("💡 Tip of the Day")
    st.info(get_tip_of_the_day())

    st.subheader("🔥 Energy Usage Heatmap")
    df_heatmap = pd.DataFrame({
        "Room": list(room_costs.keys()),
        "Usage": [cost / 8 for cost in room_costs.values()]
    })
    fig = px.density_heatmap(df_heatmap, x="Room", y="Usage", color_continuous_scale="Viridis")
    st.plotly_chart(fig, use_container_width=True)

    history = [(i, i * 2 + 5) for i in range(1, 8)]
    st.subheader("📊 Last 7 Days Usage")
    st.line_chart(pd.DataFrame(history, columns=["Day", "Usage"]).set_index("Day"))

    future = predict_future_usage(history)
    st.subheader("📈 Predicted Next Month Usage")
    st.line_chart(future)

    predicted_bill = calculate_bill(sum(future["Usage"]))
    st.metric(label="Predicted Next Month Bill (₹)", value=int(predicted_bill))

# -------------------- MAIN APP --------------------
if "users" not in st.session_state:
    st.session_state.users = {}
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "page" not in st.session_state:
    st.session_state.page = "register"
if "username" not in st.session_state:
    st.session_state.username = ""

if st.session_state.page == "register":
    register_page()
elif st.session_state.page == "login":
    login_page()
elif st.session_state.page == "dashboard" and st.session_state.logged_in:
    dashboard_page()
