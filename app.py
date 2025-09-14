import requests
import os
import json

def ask_gemini(question):
    MODEL = "gemini-1.5-flash"
    API_KEY = os.environ.get("GEMINI_API_KEY")  # Make sure you've set this in your environment
    API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={API_KEY}"

    headers = {
        "Content-Type": "application/json"
    }

    data = {
        "contents": [
            {
                "parts": [
                    {"text": question}
                ]
            }
        ]
    }

    response = requests.post(API_URL, headers=headers, data=json.dumps(data))

    if response.status_code == 200:
        res_json = response.json()
        try:
            # Navigate Gemini's response format
            return res_json['candidates'][0]['content']['parts'][0]['text'].strip()
        except (KeyError, IndexError):
            return "Error: Unexpected response format"
    else:
        return f"Error: {response.status_code} - {response.text}"

if __name__ == "__main__":
    while True:
        user_question = input("Ask a question (or type 'exit' to quit): ")
        if user_question.lower() == 'exit':
            break
        answer = ask_gemini(user_question)
        print(f"Answer: {answer}")
