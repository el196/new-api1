from fastapi import APIRouter,UploadFile,File,Form
from services.extract_text import extract_text,extract_year,extract_standard
router=APIRouter()
@router.post("/validate")
async def validate_document(file:UploadFile=File(...),document_year:int=Form(...),standard_number:str=Form(...)):
 text=extract_text(file);info=extract_standard(text)
 ext=info["value"];det=info["detected_by"]
 if det=="conflict":return {"success":False,"error_code":"STANDARD_CONFLICT","data":{"detected_by":det,"extracted_standard":ext}}
 if str(ext)!=str(standard_number):return {"success":False,"error_code":"STANDARD_NOT_MATCH","data":{"detected_by":det,"extracted_standard":ext}}
 y=extract_year(text)
 return {"success":document_year==y,"data":{"uploaded_year":document_year,"extracted_year":y,"uploaded_standard":standard_number,"extracted_standard":ext,"detected_by":det,"year_match":document_year==y,"standard_match":True,"status":"Valid" if document_year==y else "Invalid"}}
