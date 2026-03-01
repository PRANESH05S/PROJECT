import torch
from PIL import Image
import app
from torchvision import transforms

IMG = 'uploads\\1762969185_00041.jpg'
DEVICE = app.DEVICE
model = app.model

tr = transforms.Compose([
    transforms.Resize((224,224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485,0.456,0.406], std=[0.229,0.224,0.225])
])
img = Image.open(IMG).convert('RGB')
t = tr(img).unsqueeze(0)
print('tensor shape, dtype, min/max:', t.shape, t.dtype, t.min().item(), t.max().item())
print('tensor device before to:', t.device)
# ensure on same device as model
t = t.to(DEVICE)
print('tensor device after to:', t.device)
# print first conv info
try:
    first_conv = model.features[0]
    print('first conv:', first_conv)
    print('first conv weight shape:', first_conv.weight.shape)
except Exception as e:
    print('Could not access first conv:', e)

try:
    model.eval()
    with torch.no_grad():
        out = model(t)
    print('model output shape:', out.shape)
except Exception as e:
    import traceback
    print('Error when running model:')
    traceback.print_exc()
    print('Error str:', str(e))
