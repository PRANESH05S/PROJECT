# inference_pytorch_consumer.py
import torch
import torch.nn as nn
from torchvision import transforms
from PIL import Image
import numpy as np
from kafka import KafkaConsumer
import json

# ------------- CONFIG ----------------
MODEL_PATH = "model_epoch_9.pth"
KAFKA_TOPIC = "pest-images"
BOOTSTRAP_SERVERS = "localhost:9092"
CLASS_NAMES = ['aphid', 'weevil', 'caterpillar', 'healthy']  # modify as per your classes
# -------------------------------------

# Define model architecture (same as used in your training)
# If you used a custom model, define that exact architecture below:
class CNNModel(nn.Module):
    def __init__(self, num_classes=len(CLASS_NAMES)):
        super(CNNModel, self).__init__()
        self.features = nn.Sequential(
            nn.Conv2d(3, 32, kernel_size=3, stride=1, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),
            nn.Conv2d(32, 64, kernel_size=3, stride=1, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),
        )
        self.classifier = nn.Sequential(
            nn.Flatten(),
            nn.Linear(64 * 56 * 56, 256),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(256, num_classes)
        )

    def forward(self, x):
        x = self.features(x)
        x = self.classifier(x)
        return x

# Load the model
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = CNNModel()
model.load_state_dict(torch.load(MODEL_PATH, map_location=device))
model.eval().to(device)

# Image transformation (must match training preprocessing)
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406],
                         std=[0.229, 0.224, 0.225])
])

# Kafka consumer setup
consumer = KafkaConsumer(
    KAFKA_TOPIC,
    bootstrap_servers=BOOTSTRAP_SERVERS,
    value_deserializer=lambda m: json.loads(m.decode('utf-8')),
    auto_offset_reset='earliest'
)

print("🚀 Listening for pest images on Kafka...")

# Process each incoming image event
for msg in consumer:
    data = msg.value
    img_path = data['image_url']
    lat, lon = data['lat'], data['lon']

    # Load and preprocess image
    img = Image.open(img_path).convert('RGB')
    img_tensor = transform(img).unsqueeze(0).to(device)

    with torch.no_grad():
        outputs = model(img_tensor)
        _, predicted = torch.max(outputs, 1)
        label = CLASS_NAMES[predicted.item()]
        prob = torch.nn.functional.softmax(outputs, dim=1)[0][predicted.item()].item()

    print(f"🧠 Detected: {label} ({prob:.2f}) from {img_path}")

    if label != "healthy" and prob > 0.8:
        print(f"⚠️ Pest detected! Trigger spray at ({lat}, {lon})")
