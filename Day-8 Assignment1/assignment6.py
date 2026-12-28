## Assignment 6: LLM-Based Test Case Generator
##Objective: Integrate Python with the Gemini API to automatically generate at least 15 test cases from application requirements.

##Python concepts: Gemini API, .env, environment variables, JSON parsing, validation, exception handling.
##Step 1: Install required packages
##Run in CMD or terminal:

##pip install google-genai python-dotenv

##Step 3: Create assignment6.py

import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env file")

client = genai.Client(api_key=api_key)

requirement = input("Enter Application Requirements: ")

prompt = f"""
Act as a professional Software Testing Engineer.

Generate at least 15 test cases based on the following requirement:

{requirement}

Return ONLY a JSON array.

Each test case must contain:
- test_id
- scenario
- prompt
- expected_behavior
- test_type
- priority

Do not invent application features.
Generate valid JSON with at least 15 test cases.
"""

print("\nRequirement received.")
print("\nConnecting to Gemini...")
print("Generating test cases...")

try:
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    data = json.loads(response.text)

    required_fields = [
        "test_id",
        "scenario",
        "prompt",
        "expected_behavior",
        "test_type",
        "priority"
    ]

    if not isinstance(data, list) or len(data) < 15:
        raise ValueError("At least 15 test cases are required")

    for test in data:
        if not isinstance(test, dict):
            raise ValueError("Invalid test case format")

        for field in required_fields:
            if field not in test:
                raise ValueError("Missing field: " + field)

    with open("generated_test_cases.json", "w") as file:
        json.dump(data, file, indent=4)

    print("\n", len(data), "test cases generated.")
    print("\nJSON validation: PASS")
    print("File saved: generated_test_cases.json")

except json.JSONDecodeError:
    print("Error: Gemini returned invalid JSON.")

except Exception as e:
    print("API or Validation Error:", e)
