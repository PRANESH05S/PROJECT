import requests
import time

# Wait a moment for server to start fresh
time.sleep(1)

# Load and send image
img_path = 'uploads/1762969185_00041.jpg'
with open(img_path, 'rb') as f:
    files = {'file': ('1762969185_00041.jpg', f)}
    response = requests.post('http://localhost:5000/predict', files=files)

print("Status:", response.status_code)
print("Response:")
data = response.json()

# Print key fields (graphs are base64 so we'll just show existence)
for key in data:
    if key == 'image_base64':
        print(f"  {key}: [base64 image data, {len(data[key])} chars]")
    elif key == 'graphs':
        print(f"  {key}:")
        for gkey in data[key]:
            print(f"    {gkey}: [base64 PNG, {len(data[key][gkey]) if data[key][gkey] else 0} chars]")
    else:
        print(f"  {key}: {data[key]}")
