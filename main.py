
import os
import shutil
import uuid

from pathlib import Path

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from database import SessionLocal
from models import Property, Unit, Amenity, Document

from pdf_reader import process_pdf
from property_extractor import extract_property_data
from save_to_database import save_property_data

from ai_engine.rag import ask_question
from ai_engine.indexer import rebuild_vector_index


app = FastAPI(
    title="PropIntel AI",
    description="Property Document Intelligence System",
    version="1.0.0"
)


class QuestionRequest(BaseModel):
    question: str


UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# --------------------------------------------------
# HOME
# --------------------------------------------------

@app.get("/")
def home():
    return FileResponse("frontend/index.html")


# --------------------------------------------------
# UPLOAD PROPERTY BROCHURE
# --------------------------------------------------

@app.post("/upload")
async def upload_brochure(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    unique_filename = f"{uuid.uuid4().hex}.pdf"
    pdf_path = os.path.join(UPLOAD_FOLDER, unique_filename)

    try:

        # 1. Save uploaded PDF
        with open(pdf_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # 2. Extract text from PDF
        extracted_file = process_pdf(pdf_path)

        # 3. Extract property information
        property_data, extracted_text = extract_property_data(
            extracted_file
        )

        # 4. Save extracted information to database
        property_id = save_property_data(
            property_data,
            extracted_text
        )

        # 5. Automatically rebuild FAISS vector index
        indexed_chunks = rebuild_vector_index()

        return {
            "message": "Brochure processed and indexed successfully",
            "property_id": property_id,
            "filename": unique_filename,
            "indexed_chunks": indexed_chunks,
            "extracted_data": property_data
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Processing failed: {str(error)}"
        )

    finally:
        await file.close()


# --------------------------------------------------
# GET ALL PROPERTIES
# --------------------------------------------------

@app.get("/properties")
def get_properties():

    db = SessionLocal()

    try:

        properties = db.query(Property).all()

        return [
            {
                "id": p.id,
                "project_name": p.project_name,
                "developer": p.developer,
                "location": p.location,
                "land_area": p.land_area,
                "total_towers": p.total_towers,
                "total_apartments": p.total_apartments
            }
            for p in properties
        ]

    finally:
        db.close()


# --------------------------------------------------
# GET PROPERTY DETAILS
# --------------------------------------------------

@app.get("/properties/{property_id}")
def get_property(property_id: int):

    db = SessionLocal()

    try:

        property_record = db.query(Property).filter(
            Property.id == property_id
        ).first()

        if not property_record:
            raise HTTPException(
                status_code=404,
                detail="Property not found"
            )

        units = db.query(Unit).filter(
            Unit.property_id == property_id
        ).all()

        amenities = db.query(Amenity).filter(
            Amenity.property_id == property_id
        ).all()

        document = db.query(Document).filter(
            Document.property_id == property_id
        ).first()

        return {
            "id": property_record.id,
            "project_name": property_record.project_name,
            "developer": property_record.developer,
            "location": property_record.location,
            "land_area": property_record.land_area,
            "total_towers": property_record.total_towers,
            "total_apartments": property_record.total_apartments,
            "unit_types": property_record.unit_types,
            "specifications": property_record.specifications,
            "source_pages": property_record.source_pages,

            "units": [
                {
                    "unit_type": u.unit_type,
                    "area_sqft": u.area_sqft,
                    "bedrooms": u.bedrooms,
                    "toilets": u.toilets,
                    "servant_room": u.servant_room,
                    "source_page": u.source_page
                }
                for u in units
            ],

            "amenities": [a.name for a in amenities],

            "document_status": document.status if document else None
        }

    finally:
        db.close()


# --------------------------------------------------
# ASK AI ABOUT PROPERTY BROCHURES
# --------------------------------------------------

@app.post("/ask")
def ask_property_question(request: QuestionRequest):

    answer = ask_question(request.question)

    return {
        "question": request.question,
        "answer": answer
    }
