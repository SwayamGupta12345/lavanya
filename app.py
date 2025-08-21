# from flask import Flask, request, jsonify
# from flask_cors import CORS
# import requests
# import os
# from dotenv import load_dotenv

# load_dotenv()

# app = Flask(__name__)
# CORS(app)

# OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

# @app.route('/chat', methods=['POST'])
# def chat():
#     data = request.json
#     user_message = data.get("message", "")

#     headers = {
#         "Authorization": f"Bearer {OPENROUTER_API_KEY}",
#         "Content-Type": "application/json",
#         "HTTP-Referer": "http://localhost",
#         "X-Title": "OpenRouter Chatbot"
#     }

#     payload = {
#         "model": "openai/gpt-3.5-turbo",
#         "messages": [
#             {"role": "system", "content": "You are a helpful assistant."},
#             {"role": "user", "content": user_message}
#         ]
#     }

#     response = requests.post("https://openrouter.ai/api/v1/chat/completions", json=payload, headers=headers)
#     print(response.text)
#     return jsonify(response.json())

# if __name__ == '__main__':
#     app.run(debug=True)
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # adjust if needed
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Serve images from /images
app.mount("/images", StaticFiles(directory="images"), name="images")
app.mount("/audio", StaticFiles(directory="audio"), name="audio")
# Templates folder
templates = Jinja2Templates(directory="templates")

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")


@app.post("/chat")
async def chat(request: Request):
    data = await request.json()
    user_message = data.get("message", "")

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost",
        "X-Title": "OpenRouter Chatbot"
    }

    payload = {
        "model": "openai/gpt-3.5-turbo",
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": user_message}
        ]
    }

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        json=payload,
        headers=headers
    )
    return JSONResponse(content=response.json())



@app.get("/botblind")
async def botblind():
    return templates.TemplateResponse("botblind.html", {"request": {}})

@app.get("/botmute")
async def botmute():
    return templates.TemplateResponse("botmute.html", {"request": {}})

@app.get("/botcognitive")
async def botcognitive():
    return templates.TemplateResponse("botcognitive.html", {"request": {}})

@app.get("/", response_class=HTMLResponse)
async def index():
    return templates.TemplateResponse("index.html", {"request": {}})
