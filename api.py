from fastapi import FastAPI
from pydantic import BaseModel
from summarizer import summarize
from fastapi.responses import FileResponse

app = FastAPI()

class SummarizeRequest(BaseModel):
    url: str

@app.get("/")
def home():
    return FileResponse("static/index.html")

@app.post("/summarize")
def run_summary(req: SummarizeRequest):
    try:
        return {"summary": summarize(req.url)}
    except Exception as e:
        return {"error": str(e)}
