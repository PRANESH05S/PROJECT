import requests
import os
from pathlib import Path

SERVER_URL = 'http://127.0.0.1:5000'
UPLOADS_DIR = 'uploads'

# Get first image from uploads folder
images = list(Path(UPLOADS_DIR).glob('*.jpg'))[:1]
if not images:
    print('No images found in uploads folder')
    exit(1)

img_path = images[0]
print(f'Testing with image: {img_path}')

# POST the image
with open(img_path, 'rb') as f:
    files = {'file': f}
    try:
        response = requests.post(f'{SERVER_URL}/predict', files=files, timeout=30)
        print(f'Status Code: {response.status_code}')
        
        if response.status_code == 200:
            data = response.json()
            print(f"\nPrediction Results:")
            print(f"  Predicted Class: {data.get('predicted_class')}")
            print(f"  Confidence: {data.get('confidence'):.4f}")
            print(f"  All Probabilities: {data.get('all_probabilities')}")
            print(f"  Is Pest: {data.get('is_pest')}")
            print(f"  Affected Percentage: {data.get('affected_percentage'):.2f}%")
            print(f"  Filename: {data.get('filename')}")
            print(f"  Timestamp: {data.get('timestamp')}")
            print(f"  Graphs included: {list(data.get('graphs', {}).keys())}")
            print(f"  Image base64 included: {len(data.get('image_base64', '')) > 0}")
            print("\n[OK] Prediction successful!")
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Connection error: {e}")
