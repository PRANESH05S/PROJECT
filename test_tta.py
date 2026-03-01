import torch
from PIL import Image
import numpy as np
import os
import app
from torchvision import transforms

IMG = 'uploads\\1762969185_00041.jpg'
DEVICE = app.DEVICE
model = app.model

base_transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406],
                         std=[0.229, 0.224, 0.225])
])

def transform_for_size(size):
    return transforms.Compose([
        transforms.Resize((size, size)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406],
                             std=[0.229, 0.224, 0.225])
    ])

sizes = [224, 288, 384]

img = Image.open(IMG).convert('RGB')

# baseline (original single 224)
try:
    t = base_transform(img).unsqueeze(0).to(DEVICE)
    model.eval()
    with torch.no_grad():
        out = model(t)
        probs = torch.nn.functional.softmax(out, dim=1)[0].cpu().numpy()
    print('Baseline probs:', {app.CLASS_NAMES[i]: float(probs[i]) for i in range(len(probs))})
except Exception as e:
    import traceback
    print('Baseline inference error:')
    traceback.print_exc()

# TTA: for each size, original + hflip
try:
    all_probs = []
    for s in sizes:
        tr = transform_for_size(s)
        for flip in [False, True]:
            im = img.transpose(Image.FLIP_LEFT_RIGHT) if flip else img
            inp = tr(im).unsqueeze(0).to(DEVICE)
            with torch.no_grad():
                out = model(inp)
                p = torch.nn.functional.softmax(out, dim=1)[0].cpu().numpy()
                all_probs.append(p)
    avg_probs = np.mean(np.stack(all_probs, axis=0), axis=0)
    print('TTA avg probs:', {app.CLASS_NAMES[i]: float(avg_probs[i]) for i in range(len(avg_probs))})

    # Temperature scaling example (T<1 sharpens)
    T = 0.8
    logits = torch.log(torch.tensor(avg_probs) + 1e-9)
    scaled = torch.softmax(logits / T, dim=0).numpy()
    print(f'TTA + temperature {T} probs:', {app.CLASS_NAMES[i]: float(scaled[i]) for i in range(len(scaled))})

except Exception as e:
    import traceback
    print('TTA inference error:')
    traceback.print_exc()
