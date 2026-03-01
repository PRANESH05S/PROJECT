#!/usr/bin/env python3
"""
Simple test: POST image and print response with full details.
"""
import requests
import json

url = 'http://127.0.0.1:5000/predict'
with open('uploads/1762966320_00014.jpg', 'rb') as f:
    files = {'file': f}
    print("Sending POST request...")
    r = requests.post(url, files=files, timeout=30)
    
print(f"Status: {r.status_code}")
print(f"Response text: {r.text[:500]}")

if r.status_code == 200:
    data = r.json()
    print("\nPrediction Result:")
    print(f"  Class: {data.get('predicted_class')}")
    print(f"  Confidence: {data.get('confidence'):.4f}")
    print(f"  All Probs: {data.get('all_probabilities')}")
else:
    print(f"\nError response:")
    print(r.text)
