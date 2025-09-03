import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request, Depends
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from tasks import generate_video_task
from celery.result import AsyncResult
from celery_config import celery_app

load_dotenv()

app = FastAPI()

# Ensure the 'jobs' directory exists and mount it
os.makedirs("jobs", exist_ok=True)
app.mount("/jobs", StaticFiles(directory="jobs"), name="jobs")
security = HTTPBasic()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/videoCreate", status_code=202)
async def create_insights(request: Request, credentials: HTTPBasicCredentials = Depends(security)):
    expected_username = os.environ.get("BASIC_AUTH_USERNAME", "myusername")
    expected_password = os.environ.get("BASIC_AUTH_PASSWORD", "mypassword")
    if credentials.username != expected_username or credentials.password != expected_password:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    data = await request.json()

    # Dispatch the video generation task to Celery
    task = generate_video_task.delay(
        topic_name=data['message'],
        level_of_explanation=data['level'],
        age=data['age'],
        creativity_level=data['creative'],
        humour_level=data['humour'],
        character_name=data['characterName']
    )

    return JSONResponse({"task_id": task.id})


@app.get("/task_status/{task_id}")
async def get_task_status(task_id: str):
    """
    Retrieves the status and result of a Celery task.
    """
    task_result = AsyncResult(task_id, app=celery_app)

    response = {
        "task_id": task_id,
        "status": task_result.status,
        "result": task_result.result if task_result.ready() else None,
        "error": str(task_result.info) if task_result.failed() else None
    }

    return JSONResponse(response)
