
import streamlit as st

from settings import DEPARTMENTS
from db_connection import register_patient
from waiting_time_prediction import predict_waiting_time


# ==========================================
# PATIENT REGISTRATION PAGE
# ==========================================

def patient_registration_page():

    st.title("📝 Patient Registration")

    st.write(
        "Register your details to join the hospital queue."
    )

    st.markdown("---")

    # Patient registration form
    with st.form("patient_registration_form"):

        st.subheader("Patient Information")

        name = st.text_input(
            "Patient Name",
            placeholder="Enter your full name"
        )

        age = st.number_input(
            "Patient Age",
            min_value=1,
            max_value=120,
            value=25
        )

        gender = st.selectbox(
            "Gender",
            ["Male", "Female", "Other", "Prefer not to say"]
        )

        phone = st.text_input(
            "Mobile Number",
            placeholder="Enter 10-digit mobile number",
            max_chars=10
        )

        department = st.selectbox(
            "Select Department",
            DEPARTMENTS
        )

        symptoms = st.text_area(
            "Symptoms / Health Problem",
            placeholder="Briefly describe your problem"
        )

        submit = st.form_submit_button(
            "Register Patient",
            use_container_width=True
        )

        # ==================================
        # FORM VALIDATION
        # ==================================

        if submit:

            if not name.strip():

                st.error("Please enter patient name.")

            elif not age:

                st.error("Please enter patient age.")

            elif not phone.isdigit() or len(phone) != 10:

                st.error(
                    "Please enter a valid 10-digit mobile number."
                )

            else:

                try:

                    # Register patient in database
                    token = register_patient(
                        name=name.strip(),
                        age=int(age),
                        department=department,
                        symptoms=symptoms.strip()
                    )

                    st.session_state["registered_token"] = token

                    st.session_state["registered_name"] = name.strip()

                    st.session_state["registered_department"] = department

                    st.success(
                        "Patient registered successfully!"
                    )

                except Exception as error:

                    st.error(
                        f"Registration failed: {error}"
                    )

    # ======================================
    # DISPLAY REGISTRATION CONFIRMATION
    # ======================================

    if "registered_token" in st.session_state:

        st.markdown("---")

        st.subheader("🎫 Registration Confirmation")

        st.success("Your registration is complete.")

        col1, col2 = st.columns(2)

        col1.metric(
            "Queue Token",
            st.session_state["registered_token"]
        )

        col2.metric(
            "Department",
            st.session_state["registered_department"]
        )

        st.write(
            f"**Patient Name:** {st.session_state['registered_name']}"
        )

        st.info(
            "Please wait for your turn. Your estimated waiting "
            "time can be checked on the Live Queue Tracking page."
        )

        if st.button("Clear Registration Details"):

            for key in [
                "registered_token",
                "registered_name",
                "registered_department"
            ]:

                st.session_state.pop(key, None)

            st.rerun()


# ==========================================
# RUN PAGE DIRECTLY (OPTIONAL)
# ==========================================

if __name__ == "__main__":

    st.set_page_config(
        page_title="Patient Registration",
        page_icon="🏥",
        layout="wide"
    )

    patient_registration_page()
