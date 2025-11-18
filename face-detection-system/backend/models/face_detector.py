import mediapipe as mp
import cv2
import numpy as np

class FaceDetector:
    def __init__(self):
        # Initialize MediaPipe Face Detection
        self.mp_face_detection = mp.solutions.face_detection
        self.mp_face_mesh = mp.solutions.face_mesh
        self.mp_drawing = mp.solutions.drawing_utils
        
        self.face_detection = self.mp_face_detection.FaceDetection(
            min_detection_confidence=0.7,
            model_selection=1  # 0 for close-range, 1 for full-range
        )
        
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            static_image_mode=True,
            max_num_faces=10,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.5
        )
    
    def detect(self, image):
        """Detect faces and landmarks"""
        # Convert BGR to RGB
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        # Detect faces
        detection_results = self.face_detection.process(image_rgb)
        mesh_results = self.face_mesh.process(image_rgb)
        
        faces = []
        total_landmarks = 0
        
        if detection_results.detections:
            for detection in detection_results.detections:
                bboxC = detection.location_data.relative_bounding_box
                ih, iw, _ = image.shape
                
                bbox = {
                    'x': int(bboxC.xmin * iw),
                    'y': int(bboxC.ymin * ih),
                    'width': int(bboxC.width * iw),
                    'height': int(bboxC.height * ih)
                }
                
                confidence = detection.score[0]
                
                faces.append({
                    'bbox': bbox,
                    'confidence': float(confidence)
                })
        
        if mesh_results.multi_face_landmarks:
            total_landmarks = sum([len(face_landmarks.landmark) 
                                 for face_landmarks in mesh_results.multi_face_landmarks])
        
        avg_confidence = np.mean([f['confidence'] for f in faces]) if faces else 0
        
        return {
            'faces': faces,
            'avg_confidence': float(avg_confidence),
            'total_landmarks': total_landmarks,
            'mesh_results': mesh_results
        }
    
    def draw_detections(self, image, results):
        """Draw bounding boxes and landmarks on image"""
        output = image.copy()
        
        # Draw bounding boxes
        for face in results['faces']:
            bbox = face['bbox']
            conf = face['confidence']
            
            # Draw rectangle
            cv2.rectangle(
                output,
                (bbox['x'], bbox['y']),
                (bbox['x'] + bbox['width'], bbox['y'] + bbox['height']),
                (0, 255, 255),  # Cyan color
                3
            )
            
            # Draw confidence
            text = f"{conf:.2f}"
            cv2.putText(
                output,
                text,
                (bbox['x'], bbox['y'] - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (0, 255, 255),
                2
            )
        
        # Draw face mesh
        if results['mesh_results'].multi_face_landmarks:
            for face_landmarks in results['mesh_results'].multi_face_landmarks:
                self.mp_drawing.draw_landmarks(
                    image=output,
                    landmark_list=face_landmarks,
                    connections=self.mp_face_mesh.FACEMESH_TESSELATION,
                    landmark_drawing_spec=self.mp_drawing.DrawingSpec(
                        color=(80, 110, 255),
                        thickness=1,
                        circle_radius=1
                    ),
                    connection_drawing_spec=self.mp_drawing.DrawingSpec(
                        color=(80, 256, 121),
                        thickness=1
                    )
                )
        
        return output
    
    def segment(self, image):
        """Create face segmentation mask"""
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = self.face_mesh.process(image_rgb)
        
        # Create black mask
        mask = np.zeros_like(image)
        
        if results.multi_face_landmarks:
            for face_landmarks in results.multi_face_landmarks:
                # Get face contour points
                points = []
                for landmark in face_landmarks.landmark:
                    x = int(landmark.x * image.shape[1])
                    y = int(landmark.y * image.shape[0])
                    points.append([x, y])
                
                points = np.array(points, dtype=np.int32)
                
                # Create convex hull
                hull = cv2.convexHull(points)
                
                # Fill the face region
                cv2.fillConvexPoly(mask, hull, (255, 255, 255))
        
        # Apply mask to original image
        segmented = cv2.bitwise_and(image, mask)
        
        return segmented
    
    def __del__(self):
        self.face_detection.close()
        self.face_mesh.close()