# Ziro OPD Triage and Specialist Allocation Agent

## Project Overview

The Ziro OPD Triage and Specialist Allocation Agent is a Python-based clinic workflow demonstration built using Streamlit and Google Gemini API.

It helps organize fictional patient registration information, extract structured details using AI, support clinician-approved department selection, display mock specialist availability, and generate consultation slips.

**Important:** This is a demonstration project. It does not diagnose diseases, make medical decisions, or perform autonomous clinical triage.

## Technologies Used

- Python
- Streamlit
- Google Gemini API
- Google GenAI SDK
- Pandas
- Python-dotenv

## Key Features

1. Patient registration using a Streamlit form.
2. AI-powered structured patient information extraction.
3. Mock specialist directory.
4. Clinician-approved department selection.
5. Specialist availability matching.
6. Demonstration appointment slot booking.
7. Consultation slip generation.
8. English and Hindi consultation slips.
9. Downloadable consultation slips.
10. Clear demo session functionality.

## Project Structure

```text
Ziro_OPD_AI_Agent/
│
├── app.py
├── test_gemini.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env
│
├── data/
├── modules/
└── venv/
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd Ziro_OPD_AI_Agent
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Gemini API key

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_api_key_here
```

Never upload your API key to GitHub.

### 7. Run the application

```bash
python -m streamlit run app.py
```

## AI Model

The project uses Google's Gemini API with the `gemini-3.1-flash-lite` model for structured information extraction.

## Safety and Limitations

- Use fictional patient information for demonstrations.
- AI-generated summaries require human review.
- Department selection requires clinician confirmation.
- Specialist availability and appointment slots are mock data.
- The application does not provide diagnoses or treatment recommendations.

## Project Purpose

This project demonstrates how Generative AI can support administrative workflows in an outpatient department through structured information extraction, clinician-reviewed workflows, and multilingual document generation.

## Author

Developed as part of the Ziro FDE Round 3 assignment.
