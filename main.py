from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd

from financial_logic import compute_financial_summary
from llm_service import generate_report

app = FastAPI()

@app.get("/")
def root():
    return {"status": "Backend running"}


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA_PATH = "data/temp.csv"

@app.post("/upload")
async def upload_csv(file: UploadFile = File(...)):
    df = pd.read_csv(file.file)
    df.to_csv(DATA_PATH, index=False)

    return {
        "institutions": df["Institution"].unique().tolist(),
        "years": sorted(df["Year"].unique().tolist())
    }

class ReportRequest(BaseModel):
    institution: str
    year: int

@app.post("/generate-report")
async def generate(data: ReportRequest):
    df = pd.read_csv(DATA_PATH)
    df = df[
        (df["Institution"] == data.institution) &
        (df["Year"] == data.year)
    ]

    summary = compute_financial_summary(df)
    report_text = generate_report(summary, data.institution, data.year)

    return {"report": report_text}
