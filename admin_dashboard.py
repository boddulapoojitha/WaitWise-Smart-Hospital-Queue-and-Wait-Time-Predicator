
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from settings import ADMIN_USERNAME, ADMIN_PASSWORD

from settings import (
    ADMIN_USERNAME,
    ADMIN_PASSWORD,
    PATIENT_STATUSES,
    DEPARTMENTS
)

from db_connection import (
    get_patients,
    update_patient_status,
    delete_patient,
    get_department_statistics
)


# ==========================================
# ADMIN LOGIN
# ==========================================

def admin_login():

    st.title("🔐 Admin Login")

    st.write("Login to manage the hospital queue.")

    username = st.text_input(
        "Admin Username",
        placeholder="Enter username"
    )

    password = st.text_input(
        "Admin Password",
        type="password",
        placeholder="Enter password"
    )

    if st.button("Login", use_container_width=True):

        if (
            username == ADMIN_USERNAME
            and password == ADMIN_PASSWORD
        ):

            st.session_state["admin_logged_in"] = True

            st.success("Login successful!")

            st.rerun()

        else:

            st.error("Invalid username or password.")


# ==========================================
# ADMIN DASHBOARD
# ==========================================

def admin_dashboard_page():

    st.title("🏥 WaitWise Admin Dashboard")

    # Check login
    if not st.session_state.get("admin_logged_in", False):

        admin_login()

        return

    # Logout button
    if st.sidebar.button("Logout"):

        st.session_state["admin_logged_in"] = False

        st.rerun()

    st.success("Welcome, Admin!")

    # ======================================
    # GET PATIENT RECORDS
    # ======================================

    patients = get_patients()

    if patients:

        patient_df = pd.DataFrame(patients)

    else:

        patient_df = pd.DataFrame()

    # ======================================
    # DASHBOARD METRICS
    # ======================================

    total_patients = len(patients)

    waiting_patients = sum(
        1 for p in patients
        if p["status"] == "Waiting"
    )

    consultation_patients = sum(
        1 for p in patients
        if p["status"] == "In Consultation"
    )

    completed_patients = sum(
        1 for p in patients
        if p["status"] == "Completed"
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Patients",
        total_patients
    )

    col2.metric(
        "Waiting",
        waiting_patients
    )

    col3.metric(
        "In Consultation",
        consultation_patients
    )

    col4.metric(
        "Completed",
        completed_patients
    )

    st.markdown("---")

    # ======================================
    # PATIENT MANAGEMENT
    # ======================================

    st.subheader("👨‍⚕️ Patient Management")

    if not patients:

        st.info("No patient records available.")

    else:

        patient_options = {
            f'{p["token"]} - {p["name"]} ({p["status"]})': p["id"]
            for p in patients
        }

        selected_patient = st.selectbox(
            "Select Patient",
            list(patient_options.keys())
        )

        patient_id = patient_options[selected_patient]

        selected_record = next(
            p for p in patients
            if p["id"] == patient_id
        )

        st.write(
            f"**Department:** {selected_record['department']}"
        )

        st.write(
            f"**Current Status:** {selected_record['status']}"
        )

        # Update patient status
        new_status = st.selectbox(
            "Select New Status",
            PATIENT_STATUSES
        )

        if st.button(
            "Update Patient Status",
            use_container_width=True
        ):

            updated = update_patient_status(
                patient_id,
                new_status
            )

            if updated:

                st.success("Patient status updated successfully!")

                st.rerun()

            else:

                st.error("Patient record was not found.")

        # Delete patient
        st.markdown("---")

        st.subheader("🗑️ Delete Patient Record")

        confirm_delete = st.checkbox(
            "I confirm that I want to delete this patient record."
        )

        if st.button(
            "Delete Patient",
            use_container_width=True
        ):

            if confirm_delete:

                deleted = delete_patient(patient_id)

                if deleted:

                    st.success("Patient deleted successfully!")

                    st.rerun()

                else:

                    st.error("Unable to delete patient.")

            else:

                st.warning(
                    "Please confirm before deleting the record."
                )

    st.markdown("---")

    # ======================================
    # ALL PATIENT RECORDS
    # ======================================

    st.subheader("📋 All Patient Records")

    if not patient_df.empty:

        st.dataframe(
            patient_df,
            use_container_width=True,
            hide_index=True
        )

        # Download patient records
        csv_data = patient_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="⬇️ Download Patient Records",
            data=csv_data,
            file_name="waitwise_patient_records.csv",
            mime="text/csv"
        )

    else:

        st.info("No records to display.")

    st.markdown("---")

    # ======================================
    # DEPARTMENT STATISTICS
    # ======================================

    st.subheader("📊 Department Statistics")

    statistics = get_department_statistics()

    if statistics:

        stats_df = pd.DataFrame(statistics)

        st.bar_chart(
            stats_df.set_index("department")["total_patients"]
        )

        st.dataframe(
            stats_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No department statistics available.")

    st.markdown("---")

    # ======================================
    # PATIENT STATUS CHART
    # ======================================

    st.subheader("📈 Patient Status Analysis")

    if not patient_df.empty:

        status_counts = (
            patient_df["status"].value_counts()
        )

        fig, ax = plt.subplots()

        status_counts.plot(
            kind="pie",
            autopct="%1.1f%%",
            ax=ax
        )

        ax.set_ylabel("")

        ax.set_title("Patient Status Distribution")

        st.pyplot(fig)

        plt.close(fig)

    else:

        st.info("No patient status data available.")


# ==========================================
# RUN PAGE DIRECTLY (OPTIONAL)
# ==========================================

if __name__ == "__main__":

    st.set_page_config(
        page_title="WaitWise Admin Dashboard",
        page_icon="🏥",
        layout="wide"
    )

    admin_dashboard_page()
