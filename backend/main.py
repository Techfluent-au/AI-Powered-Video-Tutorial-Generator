import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request, Depends, File
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from functions.video_main_function import video_main

load_dotenv()

app = FastAPI()
security = HTTPBasic()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/videoCreate")
async def create_insights(request: Request, credentials: HTTPBasicCredentials = Depends(security)):
    expected_username = os.environ.get("BASIC_AUTH_USERNAME", "myusername")
    expected_password = os.environ.get("BASIC_AUTH_PASSWORD", "mypassword")
    if credentials.username != expected_username or credentials.password != expected_password:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    data = await request.json()
    message = data['message']
    level = data['level']
    age = data['age']
    creative = data['creative']
    humour = data['humour']
    characterName = data['characterName']

    path = video_main(message, level, age, creative, humour, characterName)
    return FileResponse(path, media_type="video/mp4")
