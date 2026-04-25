import os
from groq import Groq

def generate_report(raw_data):
    # Get API key from environment variable (SAFE way)
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": "You are a senior operations analyst. Generate a structured MIS report using ONLY the given data. Include sections: Summary, Key Metrics, Issues, Recommendations. Keep it professional and concise."
            },
            {
                "role": "user",
                "content": raw_data
            }
        ]
    )

    return response.choices[0].message.content