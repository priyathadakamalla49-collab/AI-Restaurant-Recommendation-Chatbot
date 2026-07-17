import json

from groq import Groq

from config import GROQ_API_KEY, MODEL_NAME


client = Groq(api_key=GROQ_API_KEY)


SYSTEM_PROMPT = """
You are an intent extraction assistant.

Extract the following fields from the user's request:

- city
- cuisine
- restaurant_type
- budget

Return ONLY valid JSON.

Rules:
1. Do not include explanations.
2. If a value is missing, return an empty string.
3. Budget must be a number.
4. Output must always contain all four keys.

Example:

{
  "city":"Hyderabad",
  "cuisine":"Biryani",
  "restaurant_type":"Family",
  "budget":1000
}
"""


def extract_intent(user_query: str):

    response = client.chat.completions.create(
        model=MODEL_NAME,
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": user_query
            }
        ]
    )

    output = response.choices[0].message.content.strip()

    return json.loads(output)