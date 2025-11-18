# 🎯 Face Detection System - MediaPipe & FastAPI

Sistem deteksi dan segmentasi wajah berbasis MediaPipe dengan backend FastAPI dan frontend modern dark theme.

## ✨ Fitur

- 🔍 **Face Detection** - Deteksi wajah real-time dengan bounding box
- 📍 **Face Landmarks** - 468 titik landmark wajah
- 🎭 **Face Segmentation** - Segmentasi area wajah
- 📷 **Webcam Support** - Capture langsung dari webcam
- 📤 **Upload Image** - Upload gambar dari device
- ⬇️ **Download Results** - Download hasil deteksi
- 🌙 **Dark Theme** - Desain minimalis dengan dark theme

## 🚀 Instalasi

### Backend Setup

1. **Clone repository**
```bash
git clone <repository-url>
cd face-detection-system
```

2. **Buat virtual environment**
```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Jalankan server**
```bash
python main.py
```

Server akan berjalan di `http://localhost:8000`

### Frontend Setup

1. **Install Live Server** (VSCode Extension) atau gunakan server lokal lainnya

2. **Jalankan frontend**
```bash
cd frontend
# Buka dengan Live Server atau HTTP server
python -m http.server 3000
```

Frontend akan berjalan di `http://localhost:3000`

## 📂 Struktur File
```
face-detection-system/
│
├── backend/
│   ├── main.py                 # FastAPI server utama
│   ├── models/
│   │   └── face_detector.py    # MediaPipe face detection
│   ├── utils/
│   │   └── image_processor.py  # Image processing utilities
│   └── requirements.txt        # Python dependencies
│
├── frontend/
│   ├── index.html             # Main HTML file
│   ├── css/
│   │   └── style.css          # Styling dengan dark theme
│   └── js/
│       └── app.js             # JavaScript logic
│
└── README.md                   # Documentation
```

## 🛠️ Teknologi

**Backend:**
- FastAPI - Web framework
- MediaPipe - Face detection & landmarks
- OpenCV - Image processing
- Uvicorn - ASGI server

**Frontend:**
- HTML5
- CSS3 (Gradient, Backdrop Filter, Flexbox, Grid)
- Vanilla JavaScript (Fetch API, File API, Canvas API)

## 📊 API Endpoints

### 1. Detect Faces
```http
POST /api/detect
Content-Type: multipart/form-data

Body: file (image file)

Response:
{
  "success": true,
  "faces_detected": 2,
  "confidence": 0.95,
  "landmarks": 936,
  "processing_time": 0.342,
  "image": "data:image/jpeg;base64,...",
  "faces": [...]
}
```

### 2. Segment Face
```http
POST /api/segment
Content-Type: multipart/form-data

Body: file (image file)

Response:
{
  "success": true,
  "processing_time": 0.285,
  "image": "data:image/png;base64,..."
}
```

### 3. Health Check
```http
GET /health

Response:
{
  "status": "healthy",
  "model": "mediapipe-face-detection"
}
```

## 🎨 Desain Features

- **Dark Theme** - Background gradient gelap yang eye-friendly
- **Glassmorphism** - Backdrop blur effect pada card
- **Smooth Animations** - Transisi halus pada semua interaksi
- **Responsive Design** - Tampilan optimal di semua device
- **Modern UI** - Icon, gradient, dan shadow yang menarik

## 🔧 Konfigurasi

Ubah API URL di `frontend/js/app.js`:
```javascript
const API_URL = 'http://localhost:8000';
```

## 📱 Browser Support

- Chrome/Edge (Recommended)
- Firefox
- Safari
- Opera

Webcam memerlukan HTTPS atau localhost.

## 🤝 Kontribusi

1. Fork repository
2. Buat branch fitur (`git checkout -b feature/AmazingFeature`)
3. Commit perubahan (`git commit -m 'Add some AmazingFeature'`)
4. Push ke branch (`git push origin feature/AmazingFeature`)
5. Buat Pull Request

## 📄 License

MIT License

## 👨‍💻 Developer

Dibuat dengan ❤️ menggunakan MediaPipe & FastAPI

---

**Happy Coding! 🚀**