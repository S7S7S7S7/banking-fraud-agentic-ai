# llm_reasoning.py

from openai import OpenAI

client = OpenAI()

def llm_explain(results):
    prompt = f"""
You are a banking security AI assistant.

Analyze the following system output:
{results}

Generate a professional explanation including:
1. Summary of the issue
2. Root cause
3. Risk level
4. Recommended actions

Keep it concise, clear, and human-friendly.
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"LLM Error: {e}"