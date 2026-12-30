from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from ai.routes.trends import router as trends_router
import pandas as pd
from fastapi.responses import JSONResponse

from langchain_core.messages import HumanMessage

from ai.workflow import graph


app = FastAPI(
    title="CareSync AI",
    version="1.0"
)
app.include_router(trends_router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    question: str


@app.get("/")
def root():
    return {
        "status": "running",
        "service": "CareSync AI"
    }
@app.get("/graph-data")
async def graph_data():
    df = pd.read_csv("ai/data/sample_ppg.csv")

    return JSONResponse(
        content=df.to_dict(orient="records")
    )


@app.post("/chat")
async def chat(req: ChatRequest):

    result = graph.invoke(
        {
            "messages": [
                HumanMessage(content=req.question)
            ],
            "intent": "",
            "analysis": {},
            "response": ""
        }
    )

    return {
        "response": result["response"],
        "analysis": result["analysis"],
        "intent": result["intent"]
    }