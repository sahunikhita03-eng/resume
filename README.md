# Nikhita Sahu - Dashboard Portfolio & AI Assistant

A modern, colorful, and dashboard-style portfolio website featuring a Groq-powered AI Assistant. Built with Flask, HTML, and CSS.

## Features
- **Modern Dashboard UI**: Sleek, glassmorphism-inspired layout.
- **Unscrollable Design**: Optimized to fit the viewport for a crisp, app-like experience.
- **AI Assistant**: A real-time chatbot powered by Groq's Llama 3.1 model, context-aware of Nikhita's resume.
- **Responsive Layout**: Designed to work across different screen sizes (though optimized for desktop dashboard view).

## Deployment on Render

This project is ready to be deployed on [Render](https://render.com/).

### Prerequisites
- A Render account.
- A Groq API key (from [console.groq.com](https://console.groq.com/)).

### Steps to Deploy
1. **GitHub Repository**: Ensure your code is pushed to a GitHub repository.
2. **New Web Service**:
   - On Render, click **New +** and select **Web Service**.
   - Connect your GitHub repository.
3. **Configuration**:
   - **Name**: Choose a name for your service.
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app` (This is also defined in the `Procfile`).
4. **Environment Variables**:
   - Go to the **Environment** tab on Render.
   - Add the following environment variable:
     - `GROQ_API_KEY`: Your actual Groq API key.
5. **Deploy**: Click **Create Web Service**.

## Local Setup
1. Clone the repository.
2. Create a `.env` file in the root directory and add:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the application:
   ```bash
   python app.py
   ```
5. Access via `http://127.0.0.1:5000`.
