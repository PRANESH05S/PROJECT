#!/usr/bin/env python3
"""Quick standalone inference test that does not start Flask or Spark.

This verifies that the EfficientNet-based model used by the app can run
inference and return a class prediction.
"""
import torch
import torch.nn as nn
from torchvision import transforms
from PIL import Image
import numpy as np
from pathlib import Path

CLASS_NAMES = ['Aphid', 'Weevil', 'Caterpillar', 'Healthy']

# build model (same as app)
try:
    from torchvision.models import efficientnet_v2_s, EfficientNet_V2_S_Weights
    weights = EfficientNet_V2_S_Weights.IMAGENET1K_V1
    base = efficientnet_v2_s(weights=weights)
    in_features = base.classifier[1].in_features
except Exception:
    from torchvision.models import efficientnet_v2_s
    base = efficientnet_v2_s(pretrained=True)
    in_features = base.classifier[1].in_features

base.classifier = nn.Sequential(nn.Dropout(0.3), nn.Linear(in_features, len(CLASS_NAMES)))
model = base.eval()

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
])

# choose an image
uploads = list(Path('uploads').glob('*'))
if uploads:
    img_path = uploads[0]
else:
    # create a dummy image
    import numpy as np
    arr = np.random.randint(0, 255, (224, 224, 3), dtype=np.uint8)
    img = Image.fromarray(arr)
    img_path = Path('test_dummy.jpg')
    img.save(img_path)

print(f"Testing inference on: {img_path}")
img = Image.open(img_path).convert('RGB')
img_t = transform(img).unsqueeze(0)
with torch.no_grad():
    out = model(img_t)
    probs = torch.nn.functional.softmax(out, dim=1)[0].cpu().numpy()
    idx = int(np.argmax(probs))
    print('Predicted:', CLASS_NAMES[idx], 'confidence:', float(probs[idx]))
    print('All probs:', {CLASS_NAMES[i]: float(probs[i]) for i in range(len(CLASS_NAMES))})
