import torch
import app

# Test the model directly
print("Model type:", type(app.model))
print("Model loaded:", app.model is not None)
print("Device:", app.DEVICE)

# Try forward pass
try:
    test_input = torch.randn(1, 3, 224, 224).to(app.DEVICE)
    app.model.eval()
    with torch.no_grad():
        output = app.model(test_input)
    print("Forward pass successful!")
    print("Output shape:", output.shape)
    print("Output:", output)
except Exception as e:
    import traceback
    print("Forward pass failed:")
    traceback.print_exc()

# Try with actual image
try:
    result = app.predict_pest('uploads/1762969185_00041.jpg')
    print("\nPrediction result:", result)
except Exception as e:
    import traceback
    print("\npredict_pest failed:")
    traceback.print_exc()
