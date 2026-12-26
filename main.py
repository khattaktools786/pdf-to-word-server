from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pdf2docx import Converter
import tempfile, os

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

@app.get("/")
def home():
    return {"status": "ok"}

@app.post("/convert")
async def convert(file: UploadFile = File(...)):
    pdf = tempfile.mktemp(suffix=".pdf")
    docx = tempfile.mktemp(suffix=".docx")
    with open(pdf, "wb") as f:
        f.write(await file.read())
    cv = Converter(pdf)
    cv.convert(docx)
    cv.close()
    return FileResponse(docx, filename="converted.docx")
