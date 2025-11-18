from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import cv2
import numpy as np
from models.face_detector import FaceDetector
from utils.image_processor import ImageProcessor
import base64
from io import BytesIO
from PIL import Image
import time

app = FastAPI(
    title="Face Detection API",
    description="MediaPipe Face Detection & Segmentation System",
    version="1.0.0"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize models
face_detector = FaceDetector()
image_processor = ImageProcessor()

@app.get("/")
async def root():
    return {
        "message": "Face Detection API",
        "status": "active",
        "endpoints": ["/detect", "/segment", "/health"]
    }

@app.post("/api/detect")
async def detect_faces(file: UploadFile = File(...)):
    """Detect faces in uploaded image"""
    try:
        start_time = time.time()
        
        # Read image file
        contents = await file.read()
        nparr = np.frombuffer(contents, np.uint8)
        image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        if image is None:
            raise HTTPException(status_code=400, detail="Invalid image file")
        
        # Detect faces
        results = face_detector.detect(image)
        
        # Draw detections
        output_image = face_detector.draw_detections(image, results)
        
        # Convert to base64
        _, buffer = cv2.imencode('.jpg', output_image)
        img_base64 = base64.b64encode(buffer).decode('utf-8')
        
        processing_time = time.time() - start_time
        
        return JSONResponse(content={
            "success": True,
            "faces_detected": len(results['faces']),
            "confidence": results['avg_confidence'],
            "landmarks": results['total_landmarks'],
            "processing_time": round(processing_time, 3),
            "image": f"data:image/jpeg;base64,{img_base64}",
            "faces": results['faces']
        })
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/segment")
async def segment_face(file: UploadFile = File(...)):
    """Segment face regions from image"""
    try:
        start_time = time.time()
        
        contents = await file.read()
        nparr = np.frombuffer(contents, np.uint8)
        image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        if image is None:
            raise HTTPException(status_code=400, detail="Invalid image file")
        
        # Perform segmentation
        segmented = face_detector.segment(image)
        
        # Convert to base64
        _, buffer = cv2.imencode('.png', segmented)
        img_base64 = base64.b64encode(buffer).decode('utf-8')
        
        processing_time = time.time() - start_time
        
        return JSONResponse(content={
            "success": True,
            "processing_time": round(processing_time, 3),
            "image": f"data:image/png;base64,{img_base64}"
        })
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "healthy", "model": "mediapipe-face-detection"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)