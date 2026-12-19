
import streamlit as st
import pandas as pd

from settings import DEPARTMENTS
from db_connection import get_queue
from waiting_time_prediction import predict_waiting_time


# ==========================================
# LIVE QUEUE TRACKING PAGE
# ==========================================

def queue_tracking_page():

    st.title("⏱️ Live Queue Tracking")

    st.write(
        "Track patient queue positions and estimated waiting times."
    )

    st.markdown("---")

    # ======================================
    # DEPARTMENT SELECTION
    # ======================================

    department = st.selectbox(
        "Select Hospital Department",
        DEPARTMENTS,
        key="tracking_department"
    )

    # ======================================
    # REFRESH QUEUE
    # ======================================

    col1, col2 = st.columns([3, 1])

    with col1:
        st.subheader(f"📋 {department} Queue")

    with col2:
        if st.button("🔄 Refresh Queue"):
            st.rerun()

    # ======================================
    # GET QUEUE DETAILS
    # ======================================

    try:

        queue = get_queue(department)

        if not queue:

            st.info(
                "No patients are currently waiting in this department."
            )

            return

        # ==================================
        # QUEUE SUMMARY
        # ==================================

        waiting_count = sum(
            1 for patient in queue
            if patient["status"] == "Waiting"
        )

        consultation_count = sum(
            1 for patient in queue
            if patient["status"] == "In Consultation"
        )

        col1, col2 = st.columns(2)

        col1.metric(
            "Waiting Patients",
            waiting_count
        )

        col2.metric(
            "In Consultation",
            consultation_count
        )

        st.markdown("---")

        # ==================================
        # PATIENT QUEUE DETAILS
        # ==================================

        queue_data = []

        for position, patient in enumerate(queue, start=1):

            if patient["status"] == "Waiting":

                try:

                    wait_time = predict_waiting_time(
                        patient["id"]
                    )

                    estimated_wait = f"{wait_time} minutes"

                except Exception:

                    estimated_wait = "Unavailable"

            else:

                estimated_wait = "Consultation in progress"

            queue_data.append({
                "Queue Position": position,
                "Token Number": patient["token"],
                "Patient Name": patient["name"],
                "Department": patient["department"],
                "Status": patient["status"],
                "Estimated Waiting Time": estimated_wait
            })

        # Convert to DataFrame
        queue_df = pd.DataFrame(queue_data)

        st.dataframe(
            queue_df,
            use_container_width=True,
            hide_index=True
        )

        # ==================================
        # PATIENT TOKEN SEARCH
        # ==================================

        st.markdown("---")

        st.subheader("🔍 Check Your Token")

        token = st.text_input(
            "Enter Your Queue Token",
            placeholder="Example: GEN-001"
        )

        if token:

            matching_patient = next(
                (
                    patient for patient in queue
                    if patient["token"].upper() == token.strip().upper()
                ),
                None
            )

            if matching_patient:

                st.success("Your token was found!")

                st.write(
                    f"**Patient:** {matching_patient['name']}"
                )

                st.write(
                    f"**Status:** {matching_patient['status']}"
                )

                if matching_patient["status"] == "Waiting":

                    wait_time = predict_waiting_time(
                        matching_patient["id"]
                    )

                    st.metric(
                        "Estimated Waiting Time",
                        f"{wait_time} minutes"
                    )

                elif matching_patient["status"] == "In Consultation":

                    st.info(
                        "Your consultation is currently in progress."
                    )

                else:

                    st.info(
                        f"Current status: {matching_patient['status']}"
                    )

            else:

                st.warning(
                    "Token not found in the current active queue."
                )

        # ==================================
        # QUEUE VISUALIZATION
        # ==================================

        st.markdown("---")

        st.subheader("📊 Queue Status Overview")

        status_counts = queue_df["Status"].value_counts()

        st.bar_chart(status_counts)

        st.caption(
            "Queue information is refreshed when you reload this page."
        )

    except Exception as error:

        st.error(
            f"Unable to load queue information: {error}"
        )


# ==========================================
# RUN PAGE DIRECTLY (OPTIONAL)
# ==========================================

if __name__ == "__main__":

    st.set_page_config(
        page_title="Live Queue Tracking",
        page_icon="🏥",
        layout="wide"
    )

    queue_tracking_page()
