from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict, Any, Optional
from datetime import datetime
import os

from report_builder import build_report_text
from pdf_builder import render_pdf

app = FastAPI()

OUTPUT_DIR = "generated_reports"
os.makedirs(OUTPUT_DIR, exist_ok=True)

class ReportRequest(BaseModel):
    template_key: str = "manufacturing_smb_v1"
    company_name: str
    orgnr: Optional[str] = None
    answers: Dict[str, Any]

@app.post("/api/reports")
def create_report(req: ReportRequest):
    # 1) Build content (rules + template)
    report = build_report_text(
        template_key=req.template_key,
        company_name=req.company_name,
        orgnr=req.orgnr,
        answers=req.answers,
    )

    # 2) Render PDF
    ts = datetime.utcnow().strftime("%Y%m%d%H%M%S")
    filename = f"{req.company_name.replace(' ', '_')}_{ts}.pdf"
    path = os.path.join(OUTPUT_DIR, filename)

    render_pdf(report, path)

    return {
        "status": "ok",
        "pdf_path": path,
        "title": report["title"],
        "generated_at": report["generated_at"]
    }
