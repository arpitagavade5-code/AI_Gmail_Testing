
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


def run_exploratory_agent():

    feature = input(
        "\nEnter the Gmail feature to explore: "
    )

    prompt = f"""
You are a Senior QA Engineer performing exploratory testing
on the Gmail application.

Feature to explore:
{feature}

Your task is to think like a QA Engineer and identify
unusual scenarios that traditional test suites might miss.

Generate:

1. Exploratory testing ideas
2. Unusual user behaviors
3. Edge cases
4. Potential bugs
5. High-risk areas
6. Suggested investigation steps

Do not claim that you executed any test.
These are exploratory testing ideas, not actual test results.

Use simple, professional QA terminology.
Organize your response clearly.
"""

    print("\nGemini AI is exploring potential scenarios...\n")

    response = client.interactions.create(
        model="gemini-3.6-flash",
        input=prompt
    )

    report = response.output_text

    print("\n===== EXPLORATORY TESTING REPORT =====\n")
    print(report)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    report_file = REPORTS_DIR / (
        f"exploratory_report_{timestamp}.txt"
    )

    report_file.write_text(
        report,
        encoding="utf-8"
    )

    print("\n===== REPORT SAVED =====")
    print(f"Report location: {report_file}")


if __name__ == "__main__":
    run_exploratory_agent()
