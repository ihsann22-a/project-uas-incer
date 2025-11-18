import cv2
import numpy as np
from PIL import Image

class ImageProcessor:
    @staticmethod
    def resize_image(image, max_size=1024):
        """Resize image while maintaining aspect ratio"""
        height, width = image.shape[:2]
        
        if max(height, width) > max_size:
            if height > width:
                new_height = max_size
                new_width = int(width * (max_size / height))
            else:
                new_width = max_size
                new_height = int(height * (max_size / width))
            
            image = cv2.resize(image, (new_width, new_height), 
                             interpolation=cv2.INTER_AREA)
        
        return image
    
    @staticmethod
    def enhance_image(image):
        """Apply image enhancement"""
        # Convert to LAB color space
        lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
        l, a, b = cv2.split(lab)
        
        # Apply CLAHE to L channel
        clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
        l = clahe.apply(l)
        
        # Merge channels
        enhanced = cv2.merge([l, a, b])
        enhanced = cv2.cvtColor(enhanced, cv2.COLOR_LAB2BGR)
        
        return enhanced
    
    @staticmethod
    def add_border(image, color=(0, 255, 255), thickness=5):
        """Add colored border to image"""
        return cv2.copyMakeBorder(
            image,
            thickness, thickness, thickness, thickness,
            cv2.BORDER_CONSTANT,
            value=color
        )