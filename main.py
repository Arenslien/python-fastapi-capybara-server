import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, PlainTextResponse
from pathlib import Path

NOTICE_FILE = Path(__file__).parent / "notice/notice.txt"
app = FastAPI()                 # 서버 앱 객체

@app.get("/hello")              # GET /hello 요청이 오면 해당 함수가 응답
def hello():
    return {"message": "Hi, Arenslien"}

@app.get("/notice", response_class=PlainTextResponse)             # GET /notice 요청에 공지 글을 응답
def notice():
    return NOTICE_FILE.read_text(encoding="utf-8")

@app.get("/images/capybara")    # GET
def capybara_image():
    return FileResponse("images/capybara.png")

@app.get("/images/{name}")
def number_image(name: str):
    if os.path.exists(f"images/image{name}.png"):
        return FileResponse(f"images/image{name}.png")
    else:
        return HTTPException(status_code=404, detail="Image not found")

@app.get("/tables/attendance")
def attendance_table():
    return FileResponse("tables/attendance_rewards.csv")