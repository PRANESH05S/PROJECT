#!/usr/bin/env python3
"""Inspect the saved model weights"""

import torch

model_path = "model_epoch_9.pth"
state_dict = torch.load(model_path, map_location='cpu')

print("=" * 60)
print("MODEL STATE DICT KEYS")
print("=" * 60)

keys = list(state_dict.keys())
print(f"Total keys: {len(keys)}\n")

# Group by prefix
prefixes = {}
for key in keys:
    prefix = key.split('.')[0]
    if prefix not in prefixes:
        prefixes[prefix] = []
    prefixes[prefix].append(key)

for prefix in sorted(prefixes.keys()):
    print(f"\n[{prefix}] ({len(prefixes[prefix])} keys)")
    # Show first few keys
    for key in prefixes[prefix][:3]:
        shape = state_dict[key].shape if hasattr(state_dict[key], 'shape') else 'N/A'
        print(f"  - {key}: {shape}")
    if len(prefixes[prefix]) > 3:
        print(f"  ... and {len(prefixes[prefix]) - 3} more")

# Look for classifier keys
print("\n" + "=" * 60)
print("CLASSIFIER KEYS")
print("=" * 60)
classifier_keys = [k for k in keys if 'classifier' in k]
for key in classifier_keys:
    shape = state_dict[key].shape
    print(f"{key}: {shape}")

# Check for custom layer attributes
print("\n" + "=" * 60)
print("CHECKING FOR CUSTOM ATTRIBUTES")
print("=" * 60)
if any('layer_scale' in k for k in keys):
    print("Found 'layer_scale' attributes - custom Vision Transformer variant")
if any('block' in k for k in keys):
    print("Found 'block' attributes - likely Vision Transformer or hybrid model")
