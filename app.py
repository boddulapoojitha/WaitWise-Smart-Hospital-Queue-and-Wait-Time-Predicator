


import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from patient_registration import patient_registration_page
from queue_tracking import queue_tracking_page
from admin_dashboard import admin_dashboard_page

from settings import (
    APP_NAME,
    APP_TITLE,
    DEPARTMENTS,
    ADMIN_PASSWORD,
    DATABASE_PATH,
    MODEL_PATH
)

from db_connection import (
    init_db,
    get_patients,
    register_patient,
    get_queue,
    update_patient_status
)

from waiting_time_prediction import predict_waiting_time


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🏥",
    layout="wide"
)


# ==========================================
# CUSTOM CSS
# ==========================================

def load_css():

    st.markdown("""
    <style>

    /* Main background */
    .stApp {
        background: linear-gradient(
            135deg,
            #eef5ff,
            #f8faff
        );
        color: #1e293b;
        font-family: 'Segoe UI', sans-serif;
    }

    /* Main content */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1200px;
    }

    /* Headings */
    h1 {
        color: #123b70 !important;
        font-weight: 800 !important;
    }

    h2, h3 {
        color: #1e4d85 !important;
        font-weight: 700 !important;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #123b70,
            #071d3b
        );
    }

    [data-testid="stSidebar"] * {
        color: white !important;
    }

    /* Sidebar radio buttons */
    [data-testid="stSidebar"] .stRadio label {
        font-weight: 600;
    }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(
            90deg,
            #1769aa,
            #258bd2
        );
        color: white !important;
        border: none;
        border-radius: 10px;
        padding: 0.6rem 1.2rem;
        font-weight: 600;
        transition: 0.3s;
    }

    .stButton > button:hover {
        background: #0d4778;
        transform: translateY(-2px);
        border: none;
    }

    /* Form submit buttons */
    .stFormSubmitButton > button {
        background: #1769aa;
        color: white !important;
        border-radius: 10px;
        font-weight: bold;
    }

    /* Input fields */
    .stTextInput input,
    .stNumberInput input,
    .stTextArea textarea {
        border-radius: 9px;
        border: 1px solid #cbdcf0;
    }

    /* Select boxes */
    [data-testid="stSelectbox"] {
        border-radius: 9px;
    }

    /* Metric cards */
    [data-testid="stMetric"] {
        background: white;
        padding: 20px;
        border-radius: 14px;
        border: 1px solid #dbeafe;
        box-shadow: 0 4px 12px rgba(20, 70, 120, 0.08);
    }

    [data-testid="stMetricValue"] {
        color: #1769aa;
        font-weight: 800;
    }

    [data-testid="stMetricLabel"] {
        color: #475569;
        font-weight: 600;
    }

    /* Forms */
    [data-testid="stForm"] {
        background: white;
        padding: 22px;
        border-radius: 14px;
        border: 1px solid #dbeafe;
        box-shadow: 0 4px 15px rgba(20, 70, 120, 0.06);
    }

    /* Data tables */
    [data-testid="stDataFrame"] {
        border-radius: 12px;
        overflow: hidden;
    }

    /* Alerts */
    [data-testid="stAlert"] {
        border-radius: 10px;
    }

    /* Info boxes */
    [data-testid="stAlert"] p {
        font-weight: 500;
    }

    /* Dividers */
    hr {
        border-color: #cbdcf0;
    }

    /* Footer */
    .waitwise-footer {
        text-align: center;
        color: #64748b;
        padding: 20px;
        margin-top: 30px;
        font-size: 13px;
    }

    /* Feature cards */
    .feature-card {
        background: white;
        padding: 22px;
        border-radius: 14px;
        border: 1px solid #dbeafe;
        box-shadow: 0 4px 12px rgba(20, 70, 120, 0.07);
        min-height: 115px;
        margin-bottom: 12px;
    }

    .feature-card h3 {
        color: #1769aa;
        margin-bottom: 8px;
    }

    .feature-card p {
        color: #475569;
    }

    </style>
    """, unsafe_allow_html=True)


load_css()


# ==========================================
# DATABASE INITIALIZATION
# ==========================================

init_db()


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("🏥 WaitWise")

st.sidebar.write(
    "Smart Hospital Queue Management System"
)

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Select Page",
    [
        "Home",
        "Patient Registration",
        "Live Queue Tracking",
        "Admin Dashboard"
    ]
)

st.sidebar.markdown("---")

st.sidebar.info(
    "WaitWise Project | Version 1.0"
)


# ==========================================
# HOME PAGE
# ==========================================

if page == "Home":

    st.title("🏥 Welcome to WaitWise")

    st.subheader(
        "Smart Hospital Queue and Waiting Time Predictor"
    )

    st.write("""
    WaitWise is a smart hospital queue management system.
    It helps patients register, track their queue position,
    and view estimated waiting times.
    """)

    patients = get_patients()

    total_patients = len(patients)

    waiting = sum(
        1 for p in patients
        if p["status"] == "Waiting"
    )

    completed = sum(
        1 for p in patients
        if p["status"] == "Completed"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "👥 Total Patients",
        total_patients
    )

    col2.metric(
        "⏳ Waiting Patients",
        waiting
    )

    col3.metric(
        "✅ Completed Patients",
        completed
    )

    st.markdown("---")

    st.subheader("✨ Main Features")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="feature-card">
            <h3>📝 Patient Registration</h3>
            <p>Register patients and generate queue tokens.</p>
        </div>

        <div class="feature-card">
            <h3>⏱️ Waiting Time Prediction</h3>
            <p>Estimate patient waiting time using machine learning.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="feature-card">
            <h3>📋 Live Queue Tracking</h3>
            <p>Monitor patient queue positions and statuses.</p>
        </div>

        <div class="feature-card">
            <h3>🔐 Admin Dashboard</h3>
            <p>Manage patients and hospital queues.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.warning(
        "Academic demonstration only: waiting time predictions "
        "use synthetic sample data and are not clinically validated."
    )


# ==========================================
# PATIENT REGISTRATION
# ==========================================

elif page == "Patient Registration":

    patient_registration_page()


# ==========================================
# LIVE QUEUE TRACKING
# ==========================================

elif page == "Live Queue Tracking":

    queue_tracking_page()


# ==========================================
# ADMIN DASHBOARD
# ==========================================

elif page == "Admin Dashboard":

    admin_dashboard_page()


# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

st.markdown("""
<div class="waitwise-footer">
    🏥 <b>WaitWise</b> - Smart Hospital Queue Management System
    <br>
    Developed using Python | Streamlit | SQLite | Machine Learning
    <br>
    Version 1.0
</div>
""", unsafe_allow_html=True)
