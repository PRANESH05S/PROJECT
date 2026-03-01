import torch
import pickle
from preprocessing import preprocess_image

def load_model(model_path="model.pkl"):
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    model.eval()
    print(f"✅ Model loaded successfully from: {model_path}")
    return model

def run_inference(model, image_path):
    img_tensor = preprocess_image(image_path)
    with torch.no_grad():
        output = model(img_tensor)
        _, predicted = torch.max(output, 1)
    return "Pest Detected" if predicted.item() == 1 else "No Pest Detected"
