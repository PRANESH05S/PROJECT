import sys
sys.path.insert(0, 'e:\\pranesh\\COLLEGE\\SEM 5\\BIG DATA\\PROJECT')

import torch
from app import predict_pest, model

print("Model:", model)
print("Model type:", type(model))

result = predict_pest('uploads/1762969185_00041.jpg')
print("\nResult:")
print(result)
