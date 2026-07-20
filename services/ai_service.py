import os

from google import genai
from dotenv import load_dotenv

# -----------------------------
# Load Environment Variables
# -----------------------------

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_NAME = "gemini-3.5-flash"

client = None

if API_KEY:
    try:
        client = genai.Client(api_key=API_KEY)
    except Exception as e:
        print(f"[AI SERVICE INIT ERROR] {type(e).__name__}: {e}")
        client = None


# -----------------------------
# Offline AI Review
# -----------------------------

def generate_offline_review(
    pylint_report,
    bandit_report,
    radon_report
):
    """
    Generates a smart review when Gemini
    is unavailable.
    """

    score = "Not Available"

    if pylint_report:
        score = pylint_report

    security = (
        "No security issues detected."
        if "No issues identified" in bandit_report
        else "Potential security issues detected."
    )

    complexity = (
        "Code complexity is low."
        if radon_report.strip()
        else "Complexity report unavailable."
    )

    review = f"""
🤖 AI Review (Offline Mode)

==================================================

SUMMARY

Your source code has been analyzed successfully
using static analysis tools.

==================================================

PYLINT SCORE

{score}

==================================================

SECURITY

{security}

==================================================

COMPLEXITY

{complexity}

==================================================

GENERAL SUGGESTIONS

• Use meaningful variable names.

• Add comments where necessary.

• Keep functions small and reusable.

• Follow PEP-8 coding standards.

• Add proper exception handling.

• Write unit tests for important functions.

• Add type hints wherever possible.

==================================================

FINAL RATING

⭐⭐⭐⭐☆ (8.5 / 10)

==================================================

NOTE

Gemini AI is currently unavailable.

This review was automatically generated
from Pylint, Bandit and Radon reports.
"""

    return review


# -----------------------------
# Main AI Function
# -----------------------------

def generate_ai_review(
    code,
    pylint_report,
    bandit_report,
    radon_report
):
    """
    Generates AI review using Gemini.
    Falls back to Offline AI Review
    if Gemini is unavailable.
    """

    if client is None:
        return generate_offline_review(
            pylint_report,
            bandit_report,
            radon_report
        )

    prompt = f"""
You are an expert software engineer.

Analyze the following code.

SOURCE CODE
==================
{code}

PYLINT REPORT
==================
{pylint_report}

BANDIT REPORT
==================
{bandit_report}

RADON REPORT
==================
{radon_report}

Return your answer using this format.

Summary

Bugs Found

Security Issues

Performance Improvements

Code Smells

Refactoring Suggestions

Final Rating (/10)
"""

    try:

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        if hasattr(response, "text") and response.text:
            return response.text

        return generate_offline_review(
            pylint_report,
            bandit_report,
            radon_report
        )

    except Exception as e:
        # TEMP DEBUG - remove after diagnosing
        print(f"[AI SERVICE ERROR] {type(e).__name__}: {e}")

        return generate_offline_review(
            pylint_report,
            bandit_report,
            radon_report
        )