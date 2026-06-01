import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def explain_solution(question: str, answer: str):
    try:
        prompt = f"""
        You are a math tutor.

        Question: {question}
        Answer: {answer}

        Explain step by step clearly.
        """

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful math tutor."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )

        return response.choices[0].message.content

    except Exception:
        return f"{question} simplifies to {answer}"