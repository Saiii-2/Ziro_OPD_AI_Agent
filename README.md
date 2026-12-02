# Ziro OPD Triage and Specialist Allocation Agent

## Project Overview

The Ziro OPD Triage and Specialist Allocation Agent is a Python-based demonstration application designed to simplify patient registration, patient information extraction, clinician-approved department selection, specialist availability checking, appointment booking, and consultation slip generation.

The application uses Google Gemini to extract and organize information from fictional patient registration records. All department selection and appointment allocation are controlled by the clinic staff in this demonstration.

## Technologies Used

- Python
- Streamlit
- Google Gemini API
- Google GenAI SDK
- Python-dotenv
- JSON

## Features

1. **Patient Registration**
   - Collects patient name, age, preferred language, reported symptoms, duration, and recorded vital information.
   
2. **AI-Based Information Extraction**
   - Uses Google Gemini to extract and organize reported patient information.
   - Generates a neutral summary for clinician review.
   - Identifies potentially missing information.
   
3. **Human Review**
   - Requires clinic staff to review the information.
   - Department selection remains under human control.
   
4. **Specialist Directory**
   - Displays a mock specialist directory.
   - Shows specialist departments and availability.
   
5. **Specialist Availability Matching**
   - Displays available specialists for the department selected by clinic staff.
   
6. **Appointment Booking**
   - Allows staff to select an available specialist and appointment slot.
   - Generates a demonstration OPD token number.
   
7. **Bilingual Consultation Slip**
   - Generates consultation slips in English and Hindi.
   - Includes patient and appointment information.
   - Provides a downloadable text file.
   
8. **Patient Instructions**
   - Displays basic appointment instructions in English or Hindi according to the selected language.
   
9. **Input Validation**
   - Checks required information such as patient name, symptoms, and blood pressure.
   - Prevents registration when required information is missing.
   
10. **Clear Demo Session**
    - Clears the current demonstration session and resets its token counter.

## Project Structure

```text
Ziro_OPD_AI_Agent/
│
├── app.py
├── test_gemini.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

**Note:** The `.env` file contains the private Gemini API key and must not be uploaded to GitHub.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Saiii-2/Ziro_OPD_AI_Agent.git
```

### 2. Open the project folder

```bash
cd Ziro_OPD_AI_Agent
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project directory.

Add:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own API key. Never share or commit this file.

### 5. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## Testing

The application was tested using fictional patient information.

### Successful workflow test

- Registered a fictional patient.
- Verified that patient information was displayed.
- Tested Gemini information extraction.
- Selected a department with clinician confirmation.
- Checked specialist availability.
- Selected a specialist and appointment slot.
- Generated an OPD token number.
- Generated and downloaded the consultation slip.
- Verified English and Hindi patient instructions.

### Safe failure tests

**Test 1: Missing patient name**

Expected result: The application displays a validation message asking for the patient name and does not register the patient.

**Test 2: Missing symptoms**

Expected result: The application displays a validation message asking for symptoms and does not register the patient.

Both validation tests passed.

## Safety and Limitations

- This is a demonstration application, not a production hospital management system.
- Only fictional patient information should be used for demonstration.
- Gemini is used for information extraction and organization only.
- The application does not diagnose diseases, recommend treatment, or independently determine medical urgency.
- Department selection and appointment decisions require human staff review.
- The specialist directory and appointment slots are mock data.
- Token numbers are maintained in the Streamlit session and are not persistent across cleared sessions or application restarts.
- The application does not connect to a real hospital database or booking system.

## Future Improvements

- Integrate a persistent database such as SQLite.
- Add a real clinic-approved specialist roster.
- Implement persistent appointment and token management.
- Deploy the application using Streamlit Community Cloud.
- Improve the consultation slip with PDF generation.

## GitHub Repository

https://github.com/Saiii-2/Ziro_OPD_AI_Agent

## Project Purpose

This project demonstrates how Python, Streamlit, and Generative AI can support administrative workflows through patient information extraction, human-reviewed specialist selection, appointment management, and bilingual document generation.

**Developed for the Ziro FDE Round 3 assignment.**