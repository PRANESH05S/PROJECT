#!/usr/bin/env python3
"""
Final test: POST a sample image to /predict endpoint and print the response.
"""

import requests
import json
import os
from pathlib import Path

# Find a sample image in the uploads folder
uploads_dir = Path('uploads')
sample_image = None

if uploads_dir.exists():
    for img in uploads_dir.glob('*.jpg'):
        sample_image = img
        break
    for img in uploads_dir.glob('*.png'):
        sample_image = img
        break

if not sample_image:
    print("[ERROR] No sample image found in uploads/. Please upload an image first.")
    exit(1)

print(f"[INFO] Found sample image: {sample_image}")

# POST the image to /predict
url = 'http://127.0.0.1:5000/predict'
files = {'file': open(sample_image, 'rb')}

try:
    print(f"[INFO] POSTing image to {url}...")
    response = requests.post(url, files=files)
    files['file'].close()
    
    print(f"[OK] Response status: {response.status_code}")
    
    try:
        result_json = response.json()
        print(f"[OK] Response JSON:")
        print(json.dumps(result_json, indent=2))
    except Exception as e:
        print(f"[ERROR] Could not parse JSON: {e}")
        print(f"Response text: {response.text}")
except Exception as e:
    print(f"[ERROR] Request failed: {e}")
    import traceback
    traceback.print_exc()
