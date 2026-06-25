
from fastapi import FastAPI
from app.rules import *
from app.schemas import *
from app.classifier import *
from app.summarizer import summarize
app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/sort-ticket")
def sort_ticket(ticket: TicketRequest):

    case_type, confidence = classify_case(ticket.message)

    severity = get_severity(case_type)

    department = get_department(case_type)

    summary = summarize(
        case_type,
        ticket.message
    )

    review = (
        severity == "critical"
        or case_type == "phishing_or_social_engineering"
    )

    return {
        "ticket_id": ticket.ticket_id,
        "case_type": case_type,
        "severity": severity,
        "department": department,
        "agent_summary": summary,
        "human_review_required": review,
        "confidence": confidence
    }