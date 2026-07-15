import os
import gradio as gr
from fastapi import FastAPI
from google import genai
from gradio.routes import mount_gradio_app

# Gemini Client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def generate_email(
    sender_name,
    receiver_name,
    subject,
    email_type,
    language,
    topic
):
    prompt = f"""
    Generate a professional {email_type} email.

    Sender Name: {sender_name}
    Receiver Name: {receiver_name}
    Subject: {subject}
    Topic: {topic}

    Language: {language}

    Requirements:
    - Proper greeting
    - Professional format
    - Clear body
    - Proper closing
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text

# Gradio UI
demo = gr.Interface(
    fn=generate_email,
    inputs=[
        gr.Textbox(label="Sender Name"),
        gr.Textbox(label="Receiver Name"),
        gr.Textbox(label="Subject"),
        gr.Dropdown(
            ["Formal", "Leave Request", "Complaint", "Invitation"],
            label="Email Type"
        ),
        gr.Dropdown(
            ["English", "Telugu", "Hindi"],
            label="Language"
        ),
        gr.Textbox(label="Topic")
    ],
    outputs=gr.Textbox(
        label="Generated Email",
        lines=20
    ),
    title="AI Email Generator",
    description="Generate professional emails using AI"
)

# FastAPI
app = FastAPI()

# Mount Gradio on FastAPI
app = mount_gradio_app(app, demo, path="/")

# For local testing
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=7860)
