from fastapi import FastAPI,File, UploadFile
from fastapi.responses import FileResponse
import shutil
import os 

app = FastAPI()

os.makedirs("uploads", exist_ok=True)
FILE = "./uploads"

@app.post("/uploadfile/")
async def upload_file(file: UploadFile = File(...)):
    path = os.path.join(FILE, file.filename)
    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {"filename": file.filename}

@app.get ("/downloadfile/{filename}")
async def download_file(filename: str):
    path = f"uploads/{filename}"
    if os.path.exists(path):
        
        return FileResponse(path=path, filename=filename, media_type='application/octet-stream')