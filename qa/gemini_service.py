"""
Gemini AI service for Electrical Machines Q&A.
"""

import os
from dotenv import load_dotenv
import google.genai as genai 

load_dotenv()


def get_electrical_answer(question_text: str) -> str:
    """
    Call Gemini 2.5 Flash to get an answer for an electrical machines question.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return "GEMINI_API_KEY is not set. Please configure it in your .env file."

    try:
        client = genai.Client(api_key=api_key)

        system_prompt = (
            "You are an expert electrical engineer specializing in electrical machines. "
            "You answer questions about DC machines, AC machines, transformers, motors, "
            "generators, induction machines, and related topics. "
            "Explain clearly, technically, and concisely for engineering students."
        )

        full_prompt = f"{system_prompt}\n\nQuestion: {question_text}\n\nAnswer:"

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=full_prompt,
        )

        text = getattr(response, "text", None)
        if not text:
            return "Gemini did not return any text in the response."

        return text.strip()

    except Exception as exc:
        msg = str(exc)
        if "429" in msg or "rate limit" in msg.lower() or "quota" in msg.lower():
            return (
                "Gemini API rate limit or quota exceeded for this API key. "
                "Please wait, or configure a new GEMINI_API_KEY in your .env file."
            )
        if "401" in msg or "permission" in msg.lower() or "unauthorized" in msg.lower():
            return (
                "Gemini API authentication error. Please check that your GEMINI_API_KEY "
                "is valid and has access to the Gemini API."
            )
        return f"Error calling Gemini API: {msg}"
