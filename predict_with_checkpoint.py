import torch
from torchvision.models import convnext_tiny
import torch.nn as nn
from PIL import Image
from torchvision import transforms
import os

CHECKPOINT = 'model_epoch_9.pth'
IMG = 'uploads/1762969185_00041.jpg'
DEVICE = torch.device('cpu')

# Inspect checkpoint to find classifier output size
sd = torch.load(CHECKPOINT, map_location='cpu')
# sd may be OrderedDict or dict; try common keys
state = None
if isinstance(sd, dict):
    # If it's a state_dict itself (OrderedDict), use it
    if all(isinstance(k, str) for k in sd.keys()):
        state = sd
    else:
        # try nested
        for cand in ['state_dict', 'model_state', 'model']:
            if cand in sd and isinstance(sd[cand], dict):
                state = sd[cand]
                break

if state is None:
    print('Could not find state dict in checkpoint')
    state = {}

# Attempt to find classifier final linear weight
out_features = None
in_features = None
for k, v in state.items():
    if 'classifier' in k and 'weight' in k:
        # look for shape [out, in]
        if hasattr(v, 'shape') and len(v.shape) == 2:
            out_features = v.shape[0]
            in_features = v.shape[1]
            # prefer the last classifier linear (highest index)
# If not found via keys, fall back to classifier.2.weight
if out_features is None:
    # try direct key names
    for name in ['classifier.2.weight', 'classifier.weight', 'head.weight', 'fc.weight']:
        if name in state and hasattr(state[name], 'shape') and len(state[name].shape) == 2:
            out_features = state[name].shape[0]
            in_features = state[name].shape[1]
            break

print('Detected classifier out_features =', out_features, 'in_features =', in_features)
if in_features is None:
    in_features = 768

# Build model
base = convnext_tiny(pretrained=False)

class CheckpointClassifier(nn.Module):
    def __init__(self, in_features, out_features):
        super().__init__()
        self.layernorm = nn.LayerNorm(in_features)
        self.linear = nn.Linear(in_features, out_features)
    def forward(self, x):
        x = x.view(x.size(0), -1)
        x = self.layernorm(x)
        x = self.linear(x)
        return x

if out_features is not None:
    base.classifier = CheckpointClassifier(in_features, out_features)
else:
    print('Could not detect out_features; using 102 as fallback')
    out_features = 102
    base.classifier = CheckpointClassifier(in_features, out_features)

# Load state dict
try:
    base.load_state_dict(state, strict=False)
    print('[OK] Loaded checkpoint into model (non-strict)')
except Exception as e:
    print('[WARN] Non-strict load failed:', e)

base.eval().to(DEVICE)
# Transform and predict
transform = transforms.Compose([
    transforms.Resize((224,224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485,0.456,0.406], std=[0.229,0.224,0.225])
])
img = Image.open(IMG).convert('RGB')
input_tensor = transform(img).unsqueeze(0).to(DEVICE)
with torch.no_grad():
    out = base(input_tensor)
    probs = torch.nn.functional.softmax(out, dim=1)[0].cpu().numpy()

# Print top-5
import numpy as np
idxs = np.argsort(probs)[::-1][:10]
print('Top predictions:')
for i in idxs:
    print(f'  class_{i}: {probs[i]:.6f}')

print('Done')
