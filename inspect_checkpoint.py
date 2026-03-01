import torch
import os

PATH = 'model_epoch_9.pth'
if not os.path.exists(PATH):
    print('Checkpoint not found at', PATH)
    raise SystemExit(1)

sd = torch.load(PATH, map_location='cpu')
print('Type:', type(sd))
if isinstance(sd, dict):
    keys = list(sd.keys())
    print('Top-level keys count:', len(keys))
    for k in keys[:50]:
        v = sd[k]
        t = type(v)
        if hasattr(v, 'shape'):
            print(f"{k}: tensor shape {v.shape}")
        else:
            print(f"{k}: type {t}")
    # If there is a 'state_dict' or 'model' nested dict, inspect deeper
    for candidate in ['state_dict', 'model_state', 'model', 'net']:
        if candidate in sd and isinstance(sd[candidate], dict):
            print('\nFound nested dict:', candidate)
            nested = sd[candidate]
            for i,k in enumerate(list(nested.keys())[:200]):
                v = nested[k]
                if hasattr(v, 'shape'):
                    print(f"{k}: {v.shape}")
                else:
                    print(f"{k}: {type(v)}")
            break
else:
    print('Checkpoint is not a dict; type=', type(sd))

# Try to heuristically detect classifier output size
for k in sd.keys() if isinstance(sd, dict) else []:
    if 'classifier' in k and hasattr(sd[k], 'shape'):
        print('Classifier tensor found:', k, sd[k].shape)

print('Done')
