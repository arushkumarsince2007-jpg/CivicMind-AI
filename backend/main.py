from fastapi import FastAPI, UploadFile, File, Form, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import shutil
import os
import uuid

from agents.vision_agent import detect_issue
from agents.nlp_agent import generate_complaint
from agents.authority_agent import find_authority
from agents.automation_agent import send_complaint
from agents.validation_agent import validate_image
from agents.tracking_agent import track_new_complaint, log_status_change

from database.db import engine, SessionLocal
from models.complaint_model import Complaint
from database.db import Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="CivicMind AI - Agentathon Edition")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_FOLDER = "uploads"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


# ==============================
# Home
# ==============================
@app.get("/")
def home():
    return {"message": "CivicMind AI Backend Running 🚀"}


# ==============================
# REPORT ENDPOINT (Draft Only)
# ==============================
@app.post("/report/")
async def report_issue(
    file: UploadFile = File(...),
    location: str = Form(...)
):
    try:
        unique_filename = str(uuid.uuid4()) + "_" + file.filename
        file_path = os.path.join(UPLOAD_FOLDER, unique_filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # 1️⃣ Validation Agent (Spam/Meme Filter)
        is_valid = validate_image(file_path)
        if not is_valid:
            return {"error": "Invalid civic image detected."}

        # 2️⃣ Vision Agent
        detected_issue, confidence = detect_issue(file_path)

        # If confidence low → reject
        if confidence < 0.6:
            return {"error": "Low confidence detection. Please upload clearer image."}

        # 3️⃣ Authority Agent (RAG-ready structure)
        authority = find_authority(location)

        # 4️⃣ NLP Agent (Generate Draft Only)
        complaint_text = generate_complaint(detected_issue, location)

        # 5️⃣ Save as DRAFT (Not sent yet)
        db = SessionLocal()
        new_complaint = Complaint(
            issue=detected_issue,
            location=location,
            authority=authority["department"],
            complaint_text=complaint_text,
            status="Draft"
        )

        db.add(new_complaint)
        db.commit()
        db.refresh(new_complaint)
        db.close()

        track_new_complaint(new_complaint.id, "Draft")

        return {
            "complaint_id": new_complaint.id,
            "issue_detected": detected_issue,
            "location": location,
            "authority": authority["department"],
            "complaint_text": complaint_text,
            "status": "Draft Ready for Approval"
        }

    except Exception as e:
        return {"error": str(e)}


# ==============================
# APPROVE & SEND ENDPOINT
# ==============================
class ApproveRequest(BaseModel):
    complaint_id: int
    updated_text: str


@app.post("/approve/")
async def approve_complaint(data: ApproveRequest):
    try:
        db = SessionLocal()

        complaint = db.query(Complaint).filter(
            Complaint.id == data.complaint_id
        ).first()

        if not complaint:
            return {"error": "Complaint not found"}

        # Update text if user edited
        complaint.complaint_text = data.updated_text

        # Send Email (Automation Agent)
        authority_info = {"department": complaint.authority}
        email_status = send_complaint(authority_info, data.updated_text)

        old_status = complaint.status
        complaint.status = email_status

        db.commit()
        db.refresh(complaint)
        db.close()

        log_status_change(complaint.id, old_status, complaint.status)

        return {
            "complaint_id": complaint.id,
            "authority": complaint.authority,
            "status": complaint.status
        }

    except Exception as e:
        return {"error": str(e)}