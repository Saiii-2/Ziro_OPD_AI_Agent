
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API key not found. Check your .env variable name.")
else:
    try:
        client = genai.Client(api_key=api_key)

        print("Checking available Gemini models...")

        models = client.models.list()

        for model in models:
            if "flash" in model.name.lower():
                print(model.name)

        print("\nTesting Gemini connection...")

        response = client.models.generate_content(
            model="gemini-3.1-flash-lite",
            contents="Reply with exactly: Gemini connection successful."
        )

        print("\nSUCCESS!")
        print(response.text)

    except Exception as e:
        print("\nGEMINI ERROR:")
        print(type(e).__name__)
        print(e)
