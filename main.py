from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"status": "ok"}

@app.post("/chat")
def chat(data: dict):
    message = data.get("message", "")
    return {
        "reply": f"收到：{message}"
    }
