
import os
from pathlib import Path
from datetime import datetime

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

REPORTS_DIR = Path(__file__).parent.parent / "reports"
REPORTS_DIR.mkdir(exist_ok=True)


def run_defect_agent():

    print("\n===== AI DEFECT IDENTIFICATION AGENT =====\n")

    feature = input("Enter the feature being tested: ")
    failure = input("Describe the observed failure: ")
    expected = input("Enter the expected result: ")
    actual = input("Enter the actual result: ")

    prompt = f"""
You are a Senior QA Engineer and Defect Analysis Agent.

Analyze the following testing information.

Feature:
{feature}

Observed failure or evidence:
{failure}

Expected result:
{expected}

Actual result:
{actual}

Create a professional QA defect report with the following sections:

1. Bug Title
2. Bug Description
3. Steps to Reproduce
4. Expected Result
5. Actual Result
6. Severity (suggested, with justification)
7. Priority (suggested, with justification)
8. Environment (mention unknown details if not provided)
9. Evidence / Observations
10. Possible Root Cause (hypothesis only, not confirmed)
11. Recommended Investigation

Important:
- Do not invent test evidence.
- Clearly distinguish facts from hypotheses.
- Do not claim the defect is confirmed if the evidence is insufficient.
- Suggest severity and priority, but explain that these are provisional.
- Use professional QA terminology.
- If reproduction steps are missing, clearly state that they need to be provided.
"""

    print("\nGemini AI is analyzing the failure...\n")

    response = client.interactions.create(
        model="gemini-3.6-flash",
        input=prompt
    )

    report = response.output_text

    print("\n===== AI DEFECT REPORT =====\n")
    print(report)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    report_file = REPORTS_DIR / (
        f"defect_report_{timestamp}.txt"
    )

    report_file.write_text(
        report,
        encoding="utf-8"
    )

    print("\n===== DEFECT REPORT SAVED =====")
    print(f"Report location: {report_file}")


if __name__ == "__main__":
    run_defect_agent()
