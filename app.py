
from flask import Flask, render_template, request, jsonify, send_file
import torch
import torch.nn as nn
from torchvision import transforms
from PIL import Image
from torchvision.models import convnext_tiny
import numpy as np
import io
import base64
import json
from datetime import datetime
import os
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')  
from collections import defaultdict
import pickle
import google.generativeai as genai
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
MODEL_PATH = "model_epoch_9.pth"
DEVICE = torch.device("cpu")
CLASS_NAMES = ['Aphid', 'Weevil', 'Caterpillar', 'Healthy']
PEST_CLASSES = ['Aphid', 'Weevil', 'Caterpillar']
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
])

def load_pytorch_model():
    # Initialize model and checkpoint path after all functions and variables are defined
    """Load the PyTorch model"""
    try:
        model = build_convnext_model(num_classes=len(CLASS_NAMES), pretrained_backbone=False)
        tried_paths = [
            MODEL_PATH,
            os.path.join(os.path.dirname(__file__), MODEL_PATH),
            os.path.abspath(MODEL_PATH)
        ]

        for p in tried_paths:
            if os.path.exists(p):
                try:
                    sd = torch.load(p, map_location='cpu')
                    if isinstance(sd, dict):
                        nkeys = len(sd.keys())
                        print(f"[INFO] Found checkpoint at {p} with {nkeys} keys. Attempting to load matching weights (non-strict).")
                        try:
                            model.load_state_dict(sd, strict=False)
                            print('[OK] Loaded checkpoint into model (non-strict).')
                        except Exception:
                            nested = None
                            for cand in ['state_dict', 'model_state', 'model']:
                                if cand in sd and isinstance(sd[cand], dict):
                                    nested = sd[cand]
                                    break
                            if nested is not None:
                                try:
                                    model.load_state_dict(nested, strict=False)
                                    print('[OK] Loaded nested state_dict into model (non-strict).')
                                except Exception as e2:
                                    print(f"[WARN] Could not load nested state_dict: {e2}")
                            else:
                                print('[WARN] Checkpoint state_dict could not be loaded directly; leaving backbone as initialized.')
                    else:
                        print(f"[INFO] Found checkpoint at {p} (type {type(sd)}). Skipping direct load to keep server stable.")
                except Exception as e:
                    print(f"[WARN] Could not inspect checkpoint {p}: {e}")
                break

        model.eval().to(DEVICE)
        print("[OK] Using ConvNeXt-Tiny backbone with 4-class head for inference.")
        return model
    except Exception as e:
        print("[ERROR] Error loading model: {}".format(e))
        import traceback
        traceback.print_exc()
        return None

def build_convnext_model(num_classes=4, pretrained_backbone=False):
    """Create a ConvNeXt-Tiny backbone and replace the classifier head.

    We try to match the structure of the provided checkpoint (which appears
    to be ConvNeXt-like) so that feature weights can be loaded when possible.
    """
    # Do not force downloading weights here; allow offline usage.
    base = convnext_tiny(pretrained=pretrained_backbone)
    # ConvNeXt classifier typically: Sequential(LayerNorm, Linear(in_features)) or similar
    # Determine in_features from existing classifier if present
    try:
        in_features = base.classifier[2].in_features
    except Exception:
        # fallback common channel size for convnext_tiny
        in_features = 768

    # Create a custom classifier that handles the 4D feature map [B, C, 1, 1]
    class CustomClassifier(nn.Module):
        def __init__(self, in_features, num_classes):
            super().__init__()
            self.layernorm = nn.LayerNorm(in_features)
            self.linear = nn.Linear(in_features, num_classes)
        
        def forward(self, x):
            # x is [B, C, 1, 1], flatten to [B, C]
            x = x.view(x.size(0), -1)
            x = self.layernorm(x)
            x = self.linear(x)
            return x

    base.classifier = CustomClassifier(in_features, num_classes)
    return base

def load_label_map(path_candidates=None):
    """Try to load a label mapping file (index -> label)."""
    if path_candidates is None:
        path_candidates = ["labels.txt", "label_map.txt", "index_to_label.txt", "labels.json", "label_map.json"]
    for p in path_candidates:
        if os.path.exists(p):
            try:
                if p.endswith('.json'):
                    import json
                    with open(p, 'r', encoding='utf-8') as fh:
                        return json.load(fh)
                else:
                    # simple text file: one label per line
                    with open(p, 'r', encoding='utf-8') as fh:
                        lines = [l.strip() for l in fh.readlines() if l.strip()]
                        return {i: lines[i] for i in range(len(lines))}
            except Exception:
                continue
    return None

def load_checkpoint_model(path):
    CHECKPOINT_PATH = MODEL_PATH
    model = load_pytorch_model()
    """Load the provided checkpoint into a ConvNeXt-like model with matching classifier.

    Returns (model, label_map) or (None, None) if loading failed.
    """
    if not os.path.exists(path):
        return None, None

    try:
        sd = torch.load(path, map_location='cpu')
    except Exception as e:
        print(f"[WARN] Could not load checkpoint {path}: {e}")
        return None, None

    # Find state dict
    state = None
    if isinstance(sd, dict):
        # If sd is an OrderedDict of params, use it
        if all(isinstance(k, str) for k in sd.keys()):
            state = sd
        else:
            for cand in ['state_dict', 'model_state', 'model']:
                if cand in sd and isinstance(sd[cand], dict):
                    state = sd[cand]
                    break

    if state is None:
        print('[WARN] Checkpoint did not contain a state dict')
        state = {}

    # Heuristically detect classifier dims
    out_features = None
    in_features = None
    for k, v in state.items():
        if 'classifier' in k and 'weight' in k and hasattr(v, 'shape') and len(v.shape) == 2:
            out_features = v.shape[0]
            in_features = v.shape[1]
    if out_features is None:
        for name in ['classifier.2.weight', 'classifier.weight', 'head.weight', 'fc.weight']:
            if name in state and hasattr(state[name], 'shape') and len(state[name].shape) == 2:
                out_features = state[name].shape[0]
                in_features = state[name].shape[1]
                break

    if in_features is None:
        in_features = 768

    # Build backbone
    try:
        base = convnext_tiny(pretrained=False)
    except Exception:
        from torchvision.models import convnext_tiny as _cnt
        base = _cnt(pretrained=False)

    # custom classifier that flattens [B,C,1,1] -> [B,C]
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

    base.classifier = CheckpointClassifier(in_features, out_features if out_features is not None else 102)

    # Try non-strict load
    try:
        base.load_state_dict(state, strict=False)
        print('[OK] Loaded checkpoint into checkpoint model (non-strict).')
    except Exception:
        # try nested keys already handled; continue
        print('[WARN] Non-strict load attempted; some keys may not match.')

    base.eval().to(DEVICE)
    label_map = load_label_map()
    return base, label_map

CHECKPOINT_PATH = MODEL_PATH
model = load_pytorch_model()
# Attempt to load the checkpoint model at startup
checkpoint_model, checkpoint_label_map = load_checkpoint_model(CHECKPOINT_PATH)
if checkpoint_model is not None:
    print('[OK] Checkpoint model ready for inference')
def setup_google_api(api_key=None):
    """
    Setup Google Generative AI
    For testing: Create a .env file with GOOGLE_API_KEY or pass it directly
    """
    if api_key is None:
        api_key = os.getenv('GOOGLE_API_KEY', 'AIzaSyBbuCNxhmWp73OxuPdMP65ocCshvBvovik')
    
    if api_key:
        genai.configure(api_key=api_key)
        return True
    else:
        print("[WARN] Google API Key not configured. Recommendations will be generic.")
        return False

google_api_configured = setup_google_api()
def predict_pest(image_path):
    """Run inference on a single image"""
    try:
        if model is None:
            print("[ERROR] Model not loaded. Cannot make predictions.")
            return None
        
        print("[INFO] Loading image from: {}".format(image_path))
        img = Image.open(image_path).convert('RGB')
        print("[OK] Image loaded, size: {}".format(img.size))
        
        print("[INFO] Applying transforms...")
        img_tensor = transform(img).unsqueeze(0).to(DEVICE)
        print("[OK] Tensor shape: {}, dtype: {}, device: {}".format(img_tensor.shape, img_tensor.dtype, img_tensor.device))
        
        print("[INFO] Running model inference...")

        # Only use the in-app 4-class model for predictions and graphs
        with torch.no_grad():
            outputs = model(img_tensor)
            print("[OK] Model output shape: {}, values: {}".format(outputs.shape, outputs))
            probabilities = torch.nn.functional.softmax(outputs, dim=1)[0].cpu().numpy()
            print("[OK] Probabilities: {}".format(probabilities))
            predicted_idx = np.argmax(probabilities)
            predicted_class = CLASS_NAMES[predicted_idx]
            confidence = float(probabilities[predicted_idx])
            print("[OK] Prediction: {} ({:.4f})".format(predicted_class, confidence))
        result = {
            'predicted_class': predicted_class,
            'confidence': confidence,
            'all_probabilities': {CLASS_NAMES[i]: float(probabilities[i]) for i in range(len(CLASS_NAMES))},
            'is_pest': predicted_class in PEST_CLASSES,
            'affected_percentage': (confidence * 100) if predicted_class in PEST_CLASSES else 0
        }
        print("[OK] Returning result: {}".format(result))
        return result
    except Exception as e:
        print("[ERROR] Inference error in predict_pest: {}".format(e))
        import traceback
        traceback.print_exc()
        return None
# Batch Spark-based analytics removed — this application now supports
# single-image prediction only. If you need analytics later, implement
# a separate job that consumes saved prediction records.

def get_pest_recommendations(pest_type, confidence, api_key=None):
    """
    Get recommendations from Google Generative AI
    """
    if not pest_type or pest_type == 'Healthy':
        return "No pest detected. Maintain regular crop monitoring and good agricultural practices."
    
    if google_api_configured:
        try:
            model_name = 'gemini-pro'
            prompt = f"""
            A pest detection AI has identified a {pest_type} with {confidence*100:.1f}% confidence.
            
            Please provide:
            1. Short description of this pest (2-3 sentences)
            2. Recommended organic treatment methods (3 points)
            3. Chemical treatment alternatives if needed (2 points)
            4. Prevention tips for future (2 points)
            
            Keep the response concise and practical for farmers.
            """
            
            response = genai.generate_text(
                model=model_name,
                prompt=prompt,
                temperature=0.7,
                max_output_tokens=300
            )
            return response.result if response.result else get_generic_recommendations(pest_type)
        except Exception as e:
            print(f"[WARN] Google API error: {e}. Using generic recommendations.")
            return get_generic_recommendations(pest_type)
    else:
        return get_generic_recommendations(pest_type)

def get_generic_recommendations(pest_type):
    """Fallback generic recommendations"""
    recommendations = {
        'Aphid': """
        APHID CONTROL:
        - Organic: Spray neem oil or insecticidal soap weekly
        - Chemical: Use pyrethroids or organophosphates
        - Prevention: Maintain crop rotation and avoid over-fertilizing
        """,
        'Weevil': """
        WEEVIL CONTROL:
        - Organic: Introduce parasitoid wasps or use diatomaceous earth
        - Chemical: Apply carbaryl or organophosphate pesticides
        - Prevention: Remove crop residues and practice deep ploughing
        """,
        'Caterpillar': """
        CATERPILLAR CONTROL:
        - Organic: Use Bacillus thuringiensis (Bt) spray
        - Chemical: Apply cypermethrin or chlorpyrifos
        - Prevention: Encourage natural predators like birds
        """
    }
    return recommendations.get(pest_type, "Consult local agricultural extension office.")

def create_prediction_graph(predictions_list):
    """Create a bar graph of pest predictions"""
    try:
        # Ensure all classes appear in the graph (even with zero count)
        class_counts = defaultdict(int)
        for pred in predictions_list:
            class_counts[pred['predicted_class']] += 1

        fig, ax = plt.subplots(figsize=(10, 6))
        classes = list(CLASS_NAMES)
        counts = [class_counts.get(c, 0) for c in classes]
        colors = ['#FF6B6B' if c in PEST_CLASSES else '#4ECDC4' for c in classes]
        
        ax.bar(classes, counts, color=colors)
        ax.set_xlabel('Pest Class', fontsize=12, fontweight='bold')
        ax.set_ylabel('Count', fontsize=12, fontweight='bold')
        ax.set_title('Pest Detection Distribution', fontsize=14, fontweight='bold')
        ax.grid(axis='y', alpha=0.3)
        
        
        img_buffer = io.BytesIO()
        plt.savefig(img_buffer, format='png', bbox_inches='tight')
        img_buffer.seek(0)
        img_base64 = base64.b64encode(img_buffer.getvalue()).decode()
        plt.close()
        
        return img_base64
    except Exception as e:
        print(f"[ERROR] Graph creation error: {e}")
        return None

def create_confidence_graph(predictions_list):
    """Create a pie chart of confidence distribution"""
    try:
        # For a single-image response this becomes a simple pest vs healthy pie
        pest_count = sum(1 for p in predictions_list if p.get('is_pest'))
        healthy_count = len(predictions_list) - pest_count

        fig, ax = plt.subplots(figsize=(8, 8))
        sizes = [pest_count, healthy_count]
        labels = [f'Pest\n({pest_count})', f'Healthy\n({healthy_count})']
        colors = ['#FF6B6B', '#4ECDC4']
        explode = (0.1, 0)
        
        ax.pie(sizes, explode=explode, labels=labels, colors=colors, autopct='%1.1f%%',
               shadow=True, startangle=90, textprops={'fontsize': 12, 'weight': 'bold'})
        ax.set_title('Overall Pest Detection Rate', fontsize=14, fontweight='bold')
        
        img_buffer = io.BytesIO()
        plt.savefig(img_buffer, format='png', bbox_inches='tight')
        img_buffer.seek(0)
        img_base64 = base64.b64encode(img_buffer.getvalue()).decode()
        plt.close()
        
        return img_base64
    except Exception as e:
        print(f"[ERROR] Pie chart error: {e}")
        return None

def create_confidence_distribution_graph(predictions_list):
    """Create histogram of confidence scores"""
    try:
        # Create a distribution histogram of confidence percentages.
        # If there is only one prediction this will produce a single-bar histogram.
        confidences = [p.get('confidence', 0.0) * 100 for p in predictions_list]

        fig, ax = plt.subplots(figsize=(10, 6))
        if len(confidences) == 0:
            confidences = [0]
        ax.hist(confidences, bins=10, color='#95E1D3', edgecolor='black')
        ax.set_xlabel('Confidence (%)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Frequency', fontsize=12, fontweight='bold')
        ax.set_title('Confidence Score Distribution', fontsize=14, fontweight='bold')
        ax.grid(axis='y', alpha=0.3)
        
        img_buffer = io.BytesIO()
        plt.savefig(img_buffer, format='png', bbox_inches='tight')
        img_buffer.seek(0)
        img_base64 = base64.b64encode(img_buffer.getvalue()).decode()
        plt.close()
        
        return img_base64
    except Exception as e:
        print(f"[ERROR] Distribution graph error: {e}")
        return None


@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Handle image upload and prediction"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], 
                               f"{int(datetime.now().timestamp())}_{file.filename}")
        file.save(filepath)
        print("[INFO] File saved to {}".format(filepath))
        
        result = predict_pest(filepath)
        
        if result is None:
            print("[ERROR] predict_pest returned None for {}".format(filepath))
            return jsonify({'error': 'Prediction failed - model inference error'}), 500
        
        result['filename'] = file.filename
        result['timestamp'] = datetime.now().isoformat()
        result['filepath'] = filepath
        
        
        result['recommendations'] = get_pest_recommendations(
            result['predicted_class'], 
            result['confidence']
        )
        
        
        with open(filepath, 'rb') as img_file:
            img_base64 = base64.b64encode(img_file.read()).decode()
        result['image_base64'] = img_base64
        # Also produce small graphs (as base64 PNGs) for this single prediction
        try:
            predictions_list = [result]
            class_dist_graph = create_prediction_graph(predictions_list)
            pest_rate_graph = create_confidence_graph(predictions_list)
            conf_dist_graph = create_confidence_distribution_graph(predictions_list)
            result['graphs'] = {
                'class_distribution': class_dist_graph,
                'pest_rate': pest_rate_graph,
                'confidence_distribution': conf_dist_graph
            }
        except Exception as e:
            print(f"[WARN] Graph generation failed: {e}")

        print(f"[OK] Prediction successful: {result['predicted_class']} ({result['confidence']:.2f})")
        return jsonify(result), 200
    
    except Exception as e:
        import traceback
        print(f"[ERROR] Prediction route error: {e}")
        traceback.print_exc()
        return jsonify({'error': f'Server error: {str(e)}'}), 500

# Batch prediction endpoint removed. This server supports single-image
# uploads through the /predict endpoint only.

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'device': str(DEVICE),
        'google_api_configured': google_api_configured
    }), 200

# ============================================
# ERROR HANDLERS
# ============================================
@app.errorhandler(413)
def request_entity_too_large(error):
    return jsonify({'error': 'File too large (max 50MB)'}), 413

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Route not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

# ============================================
# MAIN
# ============================================
if __name__ == '__main__':
    print("\n" + "="*60)
    print("SMART PEST DETECTION WEB APPLICATION")
    print("="*60)
    print("Flask Server: http://localhost:5000")
    print(f"PyTorch Device: {DEVICE}")
    # Removed Spark support — single-image prediction only
    print(f"Google API: {'Configured' if google_api_configured else 'Not Configured'}")
    print(f"Upload Folder: {os.path.abspath(app.config['UPLOAD_FOLDER'])}")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
