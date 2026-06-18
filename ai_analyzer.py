import google.generativeai as genai
import json
import re

GEMINI_API_KEY = "AIzaSyAn7Gs6gpbKatqSKxIddQsk2Uu4D0V9ZhA"

def analyze_resume(resume_text):
    """Analyze resume text using Google Gemini API."""
    try:
        genai.configure(api_key=GEMINI_API_KEY)
        
        # Use gemini-2.5-flash for better speed and reliability with JSON outputs.
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        prompt = f"""
You are an expert ATS resume analyzer.

Analyze the following resume:

[RESUME TEXT START]
{resume_text}
[RESUME TEXT END]

Provide the analysis strictly in JSON format with the following keys exactly as written, without any markdown formatting blocks like ```json or ``` surrounding it:
{{
    "summary": "A brief summary of the resume",
    "ats_score": 85,
    "skills": ["Skill1", "Skill2", "Skill3"],
    "missing_skills": ["SkillA", "SkillB"],
    "keyword_optimization_suggestions": ["Suggestion 1", "Suggestion 2"],
    "improvement_recommendations": ["Recommendation 1", "Recommendation 2"]
}}
"""
        
        response = model.generate_content(prompt)
        text = response.text
        
        # Try to parse the JSON
        # Clean up markdown if present
        text = text.replace("```json", "").replace("```", "").strip()
        
        try:
            data = json.loads(text)
            return data
        except json.JSONDecodeError as json_err:
            print(f"JSON Parse Error: {json_err}")
            print(f"Raw Response: {text}")
            return None
            
    except Exception as e:
        print(f"Gemini API Error: {e}")
        return None
