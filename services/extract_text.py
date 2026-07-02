from io import BytesIO
import re,pdfplumber
from docx import Document
STANDARD_NAMES={"01":["التخطيط الاستراتيجي","الرؤية والرسالة","Strategic Planning"],"02":["القيادة والحوكمة","Leadership"]}
def extract_text(file):
 n=file.filename.lower();d=file.file.read()
 if n.endswith(".pdf"):
  t=""
  with pdfplumber.open(BytesIO(d)) as pdf:
   for p in pdf.pages:t+=p.extract_text() or ""
  return t
 if n.endswith(".docx"):return "\n".join(x.text for x in Document(BytesIO(d)).paragraphs)
 if n.endswith(".txt"):return d.decode("utf-8","ignore")
 return ""
def extract_year(text):
 for p in [r"(20\d{2})",r"\d{1,2}[/-]\d{1,2}[/-](20\d{2})",r"(20\d{2})\s*/\s*20\d{2}"]:
  m=re.search(p,text)
  if m:return int(m.group(1))
 return None
def extract_standard(text):
 nv=None
 for p in [r"Standard\s*Number[:\s]*([A-Za-z0-9-]+)",r"رقم\s*المعيار[:\s]*([A-Za-z0-9-]+)",r"المعيار[:\s]*([A-Za-z0-9-]+)"]:
  m=re.search(p,text,re.I)
  if m:nv=m.group(1);break
 namev=None
 lt=text.lower()
 for sid,names in STANDARD_NAMES.items():
  for n in names:
   if n.lower() in lt:namev=sid;break
  if namev:break
 if nv and namev:return {"value":nv,"detected_by":"number_and_name" if nv==namev else "conflict"}
 if nv:return {"value":nv,"detected_by":"number"}
 if namev:return {"value":namev,"detected_by":"name"}
 return {"value":None,"detected_by":None}
