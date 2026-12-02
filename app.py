
import json
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

# 1. Load API key
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

# 2. Initialize Gemini
client = genai.Client(api_key=API_KEY) if API_KEY else None

# 3. Page configuration (must be before other Streamlit commands)
st.set_page_config(
    page_title="OPD Triage AI Agent",
    page_icon="🏥",
    layout="wide"
)

# 4. Initialize token counter
if "token_counter" not in st.session_state:
    st.session_state.token_counter = 0

# 5. Application heading
st.title("🏥 OPD Triage and Specialist Allocation Agent")

st.write("AI-powered patient registration and clinic management system.")

st.info(
    "Demonstration only. Use fictional patient information. "
    "This application does not diagnose or make medical decisions."
)

st.divider()

# 6. Patient registration
st.header("Patient Registration")

with st.form("patient_form"):

    patient_name = st.text_input("Patient Name")

    st.subheader("Patient Details")

    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input(
            "Patient Age",
            min_value=0,
            max_value=120,
            value=25
        )

    with col2:
        language = st.selectbox(
            "Preferred Language",
            ["English", "Hindi"]
        )

    st.subheader("Symptoms")

    symptoms = st.text_area(
        "Chief Complaints / Symptoms",
        placeholder="Example: Headache and fever"
    )

    duration = st.selectbox(
        "Duration",
        ["Less than 1 day", "1-3 days", "4-7 days", "More than 7 days"]
    )

    st.subheader("Vital Signs")

    col3, col4, col5 = st.columns(3)

    with col3:
        bp = st.text_input("Blood Pressure (mmHg)")

    with col4:
        pulse = st.number_input(
            "Pulse (beats/minute)",
            min_value=0,
            max_value=300,
            value=80
        )

    with col5:
        temperature = st.number_input(
            "Temperature (°C)",
            min_value=25.0,
            max_value=45.0,
            value=37.0,
            step=0.1
        )

    notes = st.text_area("Additional Notes")

    submitted = st.form_submit_button(
        "Register Patient",
        use_container_width=True
    )

# 7. Process registration
if submitted:

    if not patient_name.strip():
        st.error("Please enter the patient name.")

    elif not symptoms.strip():
        st.error("Please enter symptoms.")

    elif not bp.strip():
        st.error("Please enter blood pressure.")

    elif client is None:
        st.error("Gemini API key not found. Check your .env file.")

    else:

        patient = {
            "patient_name": patient_name.strip(),
            "age": age,
            "language": language,
            "symptoms": symptoms,
            "duration": duration,
            "blood_pressure": bp,
            "pulse": pulse,
            "temperature": temperature,
            "additional_notes": notes
        }

        st.session_state["patient"] = patient

        # Clear any previous appointment when a new patient is registered
        st.session_state.pop("booking", None)

        st.success("Patient registered successfully!")

        st.subheader("Patient Information")
        st.json(patient)

        # 8. Gemini AI integration
        st.subheader("Gemini AI Analysis")

        prompt = f"""
        You are a patient information extraction assistant.

        Extract information from the following fictional
        patient registration record.

        Do not diagnose diseases.
        Do not recommend medicines or treatments.
        Do not assign medical urgency.
        Do not invent missing information.

        Patient information:
        {json.dumps(patient)}

        Return a JSON object with these fields:

        reported_complaints: string
        extracted_symptoms: array of strings
        duration: string
        reported_vitals: object
        missing_information: array of strings
        clinician_summary: string
        needs_human_review: boolean

        Keep the summary neutral and factual.
        Set needs_human_review to true.
        """

        try:

            with st.spinner("Gemini is extracting patient information..."):

                response = client.models.generate_content(
                    model="gemini-3.1-flash-lite",
                    contents=prompt,
                    config={
                        "response_mime_type": "application/json"
                    }
                )

            extracted_data = json.loads(response.text)

            st.success("Patient information extracted successfully!")

            st.subheader("1. Reported Complaints")
            st.write(extracted_data["reported_complaints"])

            st.subheader("2. Extracted Symptoms")

            for item in extracted_data["extracted_symptoms"]:
                st.write("- " + item)

            st.subheader("3. Reported Vital Signs")
            st.json(extracted_data["reported_vitals"])

            st.subheader("4. Missing Information")

            if extracted_data["missing_information"]:
                for item in extracted_data["missing_information"]:
                    st.write("- " + item)
            else:
                st.write("No missing information identified by AI.")

            st.subheader("5. Summary for Clinician")
            st.info(extracted_data["clinician_summary"])

            st.subheader("6. Human Review")
            st.warning(
                "Human review required: "
                + str(extracted_data["needs_human_review"])
            )

            with st.expander("View Complete Extracted JSON"):
                st.json(extracted_data)

        except json.JSONDecodeError:
            st.error("Gemini returned an invalid JSON response.")

        except Exception as e:

            error_message = str(e)

            if "503" in error_message or "UNAVAILABLE" in error_message:
                st.warning(
                    "Gemini is temporarily busy. "
                    "Please try again later."
                )

            elif "429" in error_message:
                st.warning(
                    "Gemini API request limit reached. "
                    "Please try again later."
                )

            else:
                st.error("Gemini API request failed.")
                st.caption(f"Error: {type(e).__name__}")
                st.caption(error_message)


# 9. Mock Specialist Directory

st.divider()

st.header("🏥 Specialist Directory")

specialists = [
    {
        "name": "Dr. Ananya",
        "department": "General Medicine",
        "availability": "Available"
    },
    {
        "name": "Dr. Rahul",
        "department": "Neurology",
        "availability": "Available"
    },
    {
        "name": "Dr. Priya",
        "department": "Cardiology",
        "availability": "Unavailable"
    },
    {
        "name": "Dr. Kiran",
        "department": "Dermatology",
        "availability": "Available"
    }
]

st.dataframe(
    specialists,
    use_container_width=True
)


# 10. Clinician-Approved Department Selection

st.divider()

st.header("👨‍⚕️ Clinician-Approved Department Selection")

st.write(
    "Clinic staff must review the patient information "
    "and select the appropriate department."
)

department = st.selectbox(
    "Select Department",
    [
        "General Medicine",
        "Neurology",
        "Cardiology",
        "Dermatology"
    ]
)

clinician_name = st.text_input(
    "Reviewing Clinician Name"
)

approved = st.checkbox(
    "I confirm that I have reviewed the patient information "
    "and selected this department."
)

if st.button("Confirm Department Selection"):

    if not clinician_name.strip():
        st.error("Please enter the reviewing clinician's name.")

    elif not approved:
        st.error("Clinician confirmation is required.")

    else:
        st.session_state["reviewing_clinician"] = clinician_name.strip()
        st.session_state["approved_department"] = department

        st.success("Department selection recorded!")

        st.write("Selected Department:", department)
        st.write("Reviewed By:", clinician_name)


# 11. Specialist Availability Matching

st.divider()

st.header("🔎 Available Specialist Matching")

available_specialists = [
    specialist
    for specialist in specialists
    if specialist["department"] == department
    and specialist["availability"] == "Available"
]

if available_specialists:

    st.success("Available specialist(s) found!")

    for specialist in available_specialists:
        st.write("**Specialist:**", specialist["name"])
        st.write("**Department:**", specialist["department"])
        st.write("**Availability:**", specialist["availability"])

else:

    st.warning(
        "No available specialists found in this department."
    )


# 12. Appointment Slot Booking

st.divider()

st.header("📅 Appointment Slot Booking")

if available_specialists:

    specialist_names = [
        specialist["name"]
        for specialist in available_specialists
    ]

    selected_specialist = st.selectbox(
        "Select Specialist",
        specialist_names
    )

    appointment_slot = st.selectbox(
        "Select Appointment Slot",
        [
            "09:00 AM",
            "10:00 AM",
            "11:00 AM",
            "02:00 PM",
            "03:00 PM"
        ]
    )

    if st.button("Book Appointment"):

        st.session_state.token_counter += 1

        token_number = f"OPD-{st.session_state.token_counter:03d}"

        st.session_state["booking"] = {
            "token_number": token_number,
            "department": department,
            "specialist": selected_specialist,
            "appointment_time": appointment_slot
        }

        st.success("Appointment booked successfully!")

    # Display saved appointment confirmation
    if "booking" in st.session_state:

        booking = st.session_state["booking"]

        st.subheader("🎟️ Appointment Confirmation")
        st.title(booking["token_number"])

        st.write("**Department:**", booking["department"])
        st.write("**Specialist:**", booking["specialist"])
        st.write("**Appointment Time:**", booking["appointment_time"])
        st.write("**Token Number:**", booking["token_number"])

else:

    st.warning(
        "Appointment booking is unavailable "
        "because no specialist is available."
    )


# 13. Patient Consultation Slip

st.divider()

st.header("📄 Patient Consultation Slip")

if st.button("Generate Consultation Slip"):

    if "patient" not in st.session_state:
        st.warning("Please register a patient first.")

    elif "booking" not in st.session_state:
        st.warning("Please book an appointment first.")

    else:

        patient = st.session_state["patient"]
        booking = st.session_state["booking"]

        reviewing_clinician = st.session_state.get(
            "reviewing_clinician",
            "Not recorded"
        )

        if patient["language"] == "Hindi":

            consultation_slip = f"""
====================================
       ZIRO OPD परामर्श पर्ची
====================================

मरीज की जानकारी

मरीज का नाम: {patient['patient_name']}
आयु: {patient['age']}
भाषा: हिंदी

बताई गई समस्याएं

लक्षण: {patient['symptoms']}
अवधि: {patient['duration']}

दर्ज किए गए महत्वपूर्ण संकेत

ब्लड प्रेशर: {patient['blood_pressure']}
नाड़ी: {patient['pulse']}
तापमान: {patient['temperature']} °C

अपॉइंटमेंट की जानकारी

टोकन नंबर: {booking['token_number']}
विभाग: {booking['department']}
विशेषज्ञ: {booking['specialist']}
अपॉइंटमेंट का समय: {booking['appointment_time']}

समीक्षा करने वाले डॉक्टर: {reviewing_clinician}

====================================
केवल प्रदर्शन के उद्देश्य से।
मानवीय समीक्षा आवश्यक है।
====================================
"""

        else:

            consultation_slip = f"""
====================================
       ZIRO OPD CONSULTATION SLIP
====================================

PATIENT INFORMATION

Patient Name: {patient['patient_name']}
Age: {patient['age']}
Language: English

REPORTED COMPLAINTS

Symptoms: {patient['symptoms']}
Duration: {patient['duration']}

REPORTED VITAL SIGNS

Blood Pressure: {patient['blood_pressure']}
Pulse: {patient['pulse']}
Temperature: {patient['temperature']} °C

APPOINTMENT DETAILS

Token Number: {booking['token_number']}
Department: {booking['department']}
Specialist: {booking['specialist']}
Appointment Time: {booking['appointment_time']}

Reviewing Clinician: {reviewing_clinician}

====================================
For demonstration purposes only.
Requires human review.
====================================
"""

        st.text(consultation_slip)

        st.download_button(
            label="⬇️ Download Consultation Slip",
            data=consultation_slip,
            file_name="consultation_slip.txt",
            mime="text/plain"
        )


# 14. Clear Demo Session

st.divider()

st.header("🔒 Clear Demo Data")

st.write(
    "Clear the current patient information and reset the demo."
)

if st.button("Clear Demo Session"):

    st.session_state.clear()
    st.rerun()


# 15. Patient Instructions

st.divider()

st.header("📢 Patient Instructions")

if "booking" in st.session_state and "patient" in st.session_state:

    patient = st.session_state["patient"]
    booking = st.session_state["booking"]

    if patient.get("language") == "Hindi":

        st.subheader("मरीज के लिए निर्देश")

        st.info(f"""
        मरीज का नाम: {patient['patient_name']}

        आपका अपॉइंटमेंट बुक हो गया है।

        टोकन नंबर: {booking["token_number"]}

        विभाग: {booking["department"]}

        डॉक्टर: {booking["specialist"]}

        समय: {booking["appointment_time"]}

        कृपया निर्धारित समय पर संबंधित काउंटर पर जाएं।
        """)

    else:

        st.subheader("Instructions for Patient")

        st.info(f"""
        Patient Name: {patient['patient_name']}

        Your appointment has been booked successfully.

        Token Number: {booking["token_number"]}

        Department: {booking["department"]}

        Doctor: {booking["specialist"]}

        Time: {booking["appointment_time"]}

        Please visit the designated counter at your appointment time.
        """)

else:

    st.info("Register a patient and book an appointment to view instructions.")


# 16. Footer

st.divider()

st.caption("Ziro FDE Round 3 | OPD Triage AI Agent")
