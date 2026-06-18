import google.generativeai as genai
import json

GEMINI_API_KEY = "AIzaSyAn7Gs6gpbKatqSKxIddQsk2Uu4D0V9ZhA"

try:
    genai.configure(api_key=GEMINI_API_KEY)
    models = genai.list_models()
    for m in models:
        print(m.name)
except Exception as e:
    print(f"Error occurred: {e}")
