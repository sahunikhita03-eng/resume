import os
from flask import Flask, render_template, request, jsonify
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# Initialize Groq Client
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# Resume Data
resume_data = {
    "name": "Nikhita Sahu",
    "contact": {
        "phone": "9668331196",
        "email": "sahunikhita03@gmail.com",
        "linkedin": "https://linkedin.com/in/nikhita-sahu",
        "github": "https://github.com/sahunikhita03-eng",
        "location": "Berhampur, India"
    },
    "education": [
        {
            "institution": "NIST University",
            "degree": "B.Tech in Computer Science",
            "period": "2024 – 2028",
            "coursework": ["Data Structure"]
        }
    ],
    "projects": [
        {
            "title": "Phone Book in C",
            "description": "Simulates a simple phone book management system that allows users to store, retrieve, and manage contact information.",
            "tools": ["C"]
        },
        {
            "title": "Hospital Management System",
            "description": "Simulates basic operations related to hospital and patient data handling.",
            "tools": ["C", "Data Structures"]
        }
    ],
    "skills": {
        "languages": ["C", "Java", "Python"],
        "tools": ["GitHub", "VS Code", "Overleaf", "MySQL", "Linux"]
    }
}

SYSTEM_PROMPT = f"""
You are an AI assistant for {resume_data['name']}'s portfolio. 
Your goal is to answer questions about {resume_data['name']} based on the following resume data:
{resume_data}

Be professional, helpful, and concise. If the user asks something not in the resume, politely say you don't have that information but can talk about {resume_data['name']}'s projects and skills.
"""

@app.route('/')
def index():
    return render_template('index.html', data=resume_data)

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message')
    if not user_message:
        return jsonify({"error": "No message provided"}), 400

    try:
        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_message}
            ],
            temperature=0.7,
            max_tokens=500,
        )
        response = completion.choices[0].message.content
        return jsonify({"response": response})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
