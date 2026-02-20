import openai
import os

# Initialize the OpenAI client
client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def extract_lead_data(markdown_text):
    prompt = f"""
    Extract lead information from the following markdown. Return as JSON with the following fields:
    - company_name
    - decision_makers: list of {{name, title, email}}
    - revenue_estimate
    - employees
    - hq_location
    - current_ai_use
    - digital_signals
    - ai_readiness_score (1 to 10)

    Markdown:
    {markdown_text[:3000]}
    """
    try:
        response = client.chat.completions.create( # Updated API call
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You extract structured lead data from raw content."},
                {"role": "user", "content": prompt.strip()}
            ]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"[OpenAI Error] {e}")
        return ""