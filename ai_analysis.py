
import json
import logging

from google import genai

from config import GEMINI_API_KEY, GEMINI_MODEL


def generate_ai_analysis(combined_data):


    logging.info("Sending business data to Gemini AI.")

    client = genai.Client(
        api_key=GEMINI_API_KEY
    )

    combined_json = json.dumps(
        combined_data,
        indent=4
    )

    prompt = f"""
    Act as a senior business data analyst.

    Analyze the following verified business performance data.

    All monetary amounts are in Indian Rupees (INR).
    Always use ₹ and never use $.

    BUSINESS DATA:

    {combined_json}

    Provide a structured business analysis covering:

    1. Overall business performance.
    2. Best-performing and weakest categories.
    3. Revenue and profit concentration.
    4. Categories with low gross profit margins.
    5. Business risks and opportunities.
    6. Five practical recommendations for management.

    Important instructions:

    - Use the supplied figures accurately.
    - Do not invent numbers or metrics.
    - Do not assume correlation proves causation.
    - Clearly distinguish observations from recommendations.
    - Keep the analysis professional and concise.
    """

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt
    )

    if not response.text:

        raise ValueError(
            "Gemini returned an empty response."
        )

    logging.info(
        "Gemini analysis generated successfully."
    )

    return response.text
