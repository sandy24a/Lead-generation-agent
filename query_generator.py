import openai
import os

# Initialize the OpenAI client
client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_search_prompt(industry, geography, revenue_range, employee_range, keywords):
    keyword_str = ", ".join(keywords)
    prompt = f"""
    Create a Google-style search query to find mid-sized {industry} companies in {geography}, 
    with revenue between {revenue_range[0]} and {revenue_range[1]} USD, 
    and employees between {employee_range[0]} and {employee_range[1]}, 
    working in areas like {keyword_str}.
    """
    try:
        response = client.chat.completions.create( # Updated API call
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You generate structured search queries."},
                {"role": "user", "content": prompt.strip()}
            ]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"[OpenAI Error] {e}")
        return ""