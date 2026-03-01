import torch
import torch.nn as nn
from torchvision import transforms
from torchvision.models import convnext_tiny
from PIL import Image
import numpy as np

# Build model
def build_convnext_model(num_classes=4, pretrained_backbone=False):
    base = convnext_tiny(pretrained=pretrained_backbone)
    try:
        in_features = base.classifier[2].in_features
    except Exception:
        in_features = 768
    
    class CustomClassifier(nn.Module):
        def __init__(self, in_features, num_classes):
            super().__init__()
            self.layernorm = nn.LayerNorm(in_features)
            self.linear = nn.Linear(in_features, num_classes)
        
        def forward(self, x):
            x = x.view(x.size(0), -1)
            x = self.layernorm(x)
            x = self.linear(x)
            return x

    base.classifier = CustomClassifier(in_features, num_classes)
    return base

# Load model
model = build_convnext_model(num_classes=4, pretrained_backbone=False)
sd = torch.load('model_epoch_9.pth', map_location='cpu')
try:
    model.load_state_dict(sd, strict=False)
    print('[OK] Loaded checkpoint (non-strict).')
except Exception as e:
    print(f'[WARN] Could not load checkpoint: {e}')

model.eval().cpu()

# Test inference
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406],
                         std=[0.229, 0.224, 0.225])
])

try:
    img = Image.open('uploads/1762969185_00041.jpg').convert('RGB')
    print(f'Image loaded: {img.size}')
    t = transform(img).unsqueeze(0)
    print(f'Tensor shape: {t.shape}')
    
    with torch.no_grad():
        out = model(t)
    print(f'Model output: {out}')
    
    probs = torch.softmax(out, dim=1)[0].cpu().numpy()
    print(f'Probabilities: {probs}')
    print(f'Max prob: {probs.max():.4f}')
except Exception as e:
    import traceback
    print('Error:')
    traceback.print_exc()
