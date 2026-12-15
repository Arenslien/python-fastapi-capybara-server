import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, PlainTextResponse
from pathlib import Path
import csv
from pydantic import BaseModel

NOTICE_FILE = Path(__file__).parent / "notice/notice.txt"
app = FastAPI()                 # 서버 앱 객체

@app.get("/")
def root():
    return "안녕"

@app.get("/hello")              # GET /hello 요청이 오면 해당 함수가 응답
def hello(name: str):
    return {"message": f"Hi, {name}"}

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

@app.get("/tables/attendance_reward")
def attendance_reward():
    rewards = []
    with open("tables/attendance_rewards.csv", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            rewards.append({
                "day": int(row["day"]),
                "type": row["type"],
                "amount": int(row["amount"]),
            })
    return { "rewards": rewards }

@app.get("/calculate/add")
def add(number1: int, number2: int):
    return { "result": number1 + number2 }

@app.get("/calculate/sub")
def sub(number1: int, number2: int):
    return { "result": number1 - number2 }

@app.get("/calculate/mul")
def mul(number1: int, number2: int):
    return { "result": number1 * number2 }

@app.get("/calculate/div")
def div(number1: int, number2: int):
    if number2 == 0:
        raise HTTPException(status_code=400, detail="Division by zero")
    return { "result": number1 / number2 }

class AccountRequest(BaseModel):
    email: str
    password: str

accounts = {}

# POST /auth/register 요청이 오면 본문의 계정을 저장한다.
@app.post("/auth/register")
def register(body: AccountRequest):
    if body.email in accounts:
        raise HTTPException(status_code=400, detail="Email already registered")

    accounts[body.email] = body.password
    return { "result": True }

# POST /auth/login
@app.post("/auth/login")
def login(body: AccountRequest):
    if accounts.get(body.email) != body.password:
        raise HTTPException(status_code=401, detail="Incorrect email or password")

    return { "email": body.email }
