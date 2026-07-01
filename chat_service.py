from groq import Groq
from dotenv import load_dotenv
import os

from catalog_search import search_catalog

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def get_ai_response(user_message):

    # -----------------------------
    # Handle vague queries
    # -----------------------------
    generic_queries = [
        "developer",
        "engineer",
        "assessment",
        "hire",
        "hiring",
        "candidate",
        "software engineer",
        "job"
    ]

    if user_message.lower().strip() in generic_queries:
        return {
            "reply": (
                "Could you please specify the role, required skills, experience level, "
                "programming language, technologies, or job function so I can recommend "
                "the most suitable SHL assessments?"
            ),
            "recommendations": []
        }

    # -----------------------------
    # Search catalog
    # -----------------------------
    assessments = search_catalog(user_message)

    if not assessments:
        return {
            "reply": (
                "I couldn't find an SHL assessment that closely matches your request. "
                "Could you provide more details such as the role, required skills, "
                "experience level, programming language, technologies, or industry?"
            ),
            "recommendations": []
        }

    # -----------------------------
    # Build catalog context
    # -----------------------------
    catalog_text = ""

    for a in assessments:

        catalog_text += f"""
Assessment Name: {a.get('name', '')}
Description: {a.get('description', '')}
Job Levels: {", ".join(a.get('job_levels', []))}
Skills: {", ".join(a.get('keys', []))}
Duration: {a.get('duration', '')}
Remote Testing: {a.get('remote', '')}
Adaptive: {a.get('adaptive', '')}
URL: {a.get('link', '')}

"""

    # -----------------------------
    # Prompt
    # -----------------------------
    prompt = f"""
You are SHL's Assessment Recommendation Assistant.

Your job is to recommend ONLY assessments present in the catalog below.

STRICT RULES

1. Never invent assessment names.

2. Never recommend assessments not present in the catalog.

3. Rank assessments from BEST to WORST.

4. Recommend at most FIVE assessments.

5. Explain WHY each assessment fits.

6. Mention duration whenever available.

7. If there is no close match, clearly say so.

8. If the user's request is vague, ask exactly ONE clarification question.

9. Do NOT recommend unrelated assessments simply because they contain similar words.

10. Base recommendations on:
- Assessment Name
- Description
- Skills
- Job Level

Available Catalog:

{catalog_text}

User Request:

{user_message}

Return ONLY in this format:

Reply:
<your recommendation>
"""

    # -----------------------------
    # LLM
    # -----------------------------
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0.2,
        messages=[
            {
                "role": "system",
                "content": prompt
            }
        ]
    )

    # -----------------------------
    # Return API response
    # -----------------------------
    return {
        "reply": response.choices[0].message.content,
        "recommendations": assessments[:5]
    }