#!/usr/bin/env python3
"""Test script to verify predictions work"""

import requests
import json
from pathlib import Path

# Check if there's a test image or create one
test_images = list(Path('uploads').glob('*')) if Path('uploads').exists() else []

if not test_images:
    # Create a simple test image
    from PIL import Image
    import numpy as np
    
    print("📸 Creating a test image...")
    img_array = np.random.randint(0, 256, (224, 224, 3), dtype=np.uint8)
    img = Image.fromarray(img_array)
    test_path = 'test_image.jpg'
    img.save(test_path)
    print(f"✅ Test image created: {test_path}")
else:
    test_path = str(test_images[0])
    print(f"📸 Using existing image: {test_path}")

# Test the /predict endpoint
print("\n🔍 Testing /predict endpoint...")
print(f"Sending request to http://localhost:5000/predict")

try:
    with open(test_path, 'rb') as f:
        files = {'file': (Path(test_path).name, f, 'image/jpeg')}
        response = requests.post('http://localhost:5000/predict', files=files, timeout=30)
    
    print(f"Status Code: {response.status_code}")
    print(f"Response Headers: {dict(response.headers)}")
    
    try:
        result = response.json()
        print(f"\n📊 Response JSON:")
        print(json.dumps(result, indent=2))
    except:
        print(f"\n📝 Response Text:")
        print(response.text)

except requests.exceptions.ConnectionError:
    print("❌ Connection failed! Is the Flask server running on port 5000?")
except Exception as e:
    print(f"❌ Error: {e}")
