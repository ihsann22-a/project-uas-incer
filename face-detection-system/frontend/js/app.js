// API Configuration
const API_URL = 'http://localhost:8000';

// DOM Elements
const uploadArea = document.getElementById('uploadArea');
const fileInput = document.getElementById('fileInput');
const previewImage = document.getElementById('previewImage');
const uploadPlaceholder = document.getElementById('uploadPlaceholder');
const detectBtn = document.getElementById('detectBtn');
const webcam = document.getElementById('webcam');
const canvas = document.getElementById('canvas');
const captureBtn = document.getElementById('captureBtn');
const resultsContainer = document.getElementById('resultsContainer');
const resultsContent = document.getElementById('resultsContent');
const resultImage = document.getElementById('resultImage');
const loadingOverlay = document.getElementById('loadingOverlay');
const downloadBtn = document.getElementById('downloadBtn');

// Stats elements
const facesCount = document.getElementById('facesCount');
const confidence = document.getElementById('confidence');
const processTime = document.getElementById('processTime');
const landmarks = document.getElementById('landmarks');

// State
let currentImage = null;
let processedImageData = null;
let webcamStream = null;

// Tab Switching
document.querySelectorAll('.tab-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        const tab = btn.dataset.tab;
        
        // Update buttons
        document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        
        // Update content
        document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
        document.getElementById(`${tab}-tab`).classList.add('active');
        
        // Start/stop webcam
        if (tab === 'webcam') {
            startWebcam();
        } else {
            stopWebcam();
        }
    });
});

// Upload Area Click
uploadArea.addEventListener('click', () => {
    fileInput.click();
});

// File Input Change
fileInput.addEventListener('change', (e) => {
    const file = e.target.files[0];
    if (file) {
        const reader = new FileReader();
        reader.onload = (event) => {
            currentImage = file;
            previewImage.src = event.target.result;
            previewImage.style.display = 'block';
            uploadPlaceholder.style.display = 'none';
            detectBtn.style.display = 'flex';
            
            // Reset results
            resetResults();
        };
        reader.readAsDataURL(file);
    }
});

// Prevent default drag behaviors
['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
    uploadArea.addEventListener(eventName, preventDefaults, false);
});

function preventDefaults(e) {
    e.preventDefault();
    e.stopPropagation();
}

// Highlight drop area
['dragenter', 'dragover'].forEach(eventName => {
    uploadArea.addEventListener(eventName, () => {
        uploadArea.style.borderColor = '#06b6d4';
        uploadArea.style.background = 'rgba(31, 41, 55, 0.5)';
    }, false);
});

['dragleave', 'drop'].forEach(eventName => {
    uploadArea.addEventListener(eventName, () => {
        uploadArea.style.borderColor = '#4b5563';
        uploadArea.style.background = 'transparent';
    }, false);
});

// Handle drop
uploadArea.addEventListener('drop', (e) => {
    const dt = e.dataTransfer;
    const file = dt.files[0];
    
    if (file && file.type.startsWith('image/')) {
        fileInput.files = dt.files;
        const event = new Event('change');
        fileInput.dispatchEvent(event);
    }
}, false);

// Detect Faces Button
detectBtn.addEventListener('click', async () => {
    if (!currentImage) return;
    
    showLoading(true);
    
    try {
        const formData = new FormData();
        formData.append('file', currentImage);
        
        const response = await fetch(`${API_URL}/api/detect`, {
            method: 'POST',
            body: formData
        });
        
        if (!response.ok) {
            throw new Error('Detection failed');
        }
        
        const data = await response.json();
        
        if (data.success) {
            displayResults(data);
        } else {
            alert('Detection failed. Please try again.');
        }
        
    } catch (error) {
        console.error('Error:', error);
        alert('Error processing image. Make sure the backend is running.');
    } finally {
        showLoading(false);
    }
});

// Webcam Functions
async function startWebcam() {
    try {
        webcamStream = await navigator.mediaDevices.getUserMedia({
            video: {
                width: { ideal: 1280 },
                height: { ideal: 720 }
            }
        });
        webcam.srcObject = webcamStream;
    } catch (error) {
        console.error('Error accessing webcam:', error);
        alert('Could not access webcam. Please check permissions.');
    }
}

function stopWebcam() {
    if (webcamStream) {
        webcamStream.getTracks().forEach(track => track.stop());
        webcam.srcObject = null;
    }
}

// Capture Photo from Webcam
captureBtn.addEventListener('click', () => {
    canvas.width = webcam.videoWidth;
    canvas.height = webcam.videoHeight;
    
    const ctx = canvas.getContext('2d');
    ctx.drawImage(webcam, 0, 0);
    
    canvas.toBlob((blob) => {
        currentImage = new File([blob], 'webcam-capture.jpg', { type: 'image/jpeg' });
        
        const dataUrl = canvas.toDataURL('image/jpeg');
        previewImage.src = dataUrl;
        previewImage.style.display = 'block';
        uploadPlaceholder.style.display = 'none';
        detectBtn.style.display = 'flex';
        
        // Switch to upload tab
        document.querySelector('.tab-btn[data-tab="upload"]').click();
        
        // Reset results
        resetResults();
    }, 'image/jpeg', 0.95);
});

// Display Results
function displayResults(data) {
    processedImageData = data.image;
    
    // Show results container
    resultsContainer.querySelector('.empty-state').style.display = 'none';
    resultsContent.style.display = 'block';
    
    // Set result image
    resultImage.src = data.image;
    
    // Update stats
    facesCount.textContent = data.faces_detected;
    confidence.textContent = `${Math.round(data.confidence * 100)}%`;
    processTime.textContent = `${data.processing_time}s`;
    landmarks.textContent = data.landmarks;
    
    // Smooth scroll to results
    resultsContent.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

// Reset Results
function resetResults() {
    resultsContainer.querySelector('.empty-state').style.display = 'flex';
    resultsContent.style.display = 'none';
    processedImageData = null;
}

// Download Result
downloadBtn.addEventListener('click', () => {
    if (!processedImageData) return;
    
    const link = document.createElement('a');
    link.href = processedImageData;
    link.download = `face-detection-result-${Date.now()}.jpg`;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
});

// Show/Hide Loading
function showLoading(show) {
    loadingOverlay.style.display = show ? 'flex' : 'none';
}

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    console.log('Face Detection System Initialized');
    console.log('Backend API:', API_URL);
});