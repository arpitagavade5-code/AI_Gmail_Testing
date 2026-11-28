import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found")

client = genai.Client(api_key=api_key)


def understand_requirement(requirement):

    prompt = f"""
    You are a Senior QA Engineer and Requirement Understanding Agent.

    Analyze the following software requirement.

    Requirement:
    {requirement}

    Generate test scenarios in these categories:
    1. Positive test cases
    2. Negative test cases
    3. Edge cases

    For every test case provide:
    - Test Case ID
    - Test Scenario
    - Test Steps
    - Expected Result
    - Test Type (Positive, Negative, or Edge)

    Use simple, professional QA language.
    Do not invent features that are not mentioned in the requirement.
    """

    response = client.interactions.create(
        model="gemini-3.6-flash",
        input=prompt
    )

    return response.output_text