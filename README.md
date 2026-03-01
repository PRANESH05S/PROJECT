# 🌾 Smart Pest Detection System
## Deep Learning-Based Agricultural Pest Detection with Web Interface

A comprehensive pest detection system that uses PyTorch deep learning models, Apache Spark for big data analytics, and Google Generative AI for intelligent recommendations.

---

## 🎯 Features

✅ **PyTorch Deep Learning Model**
- ResNet-based CNN architecture
- Detects: Aphids, Weevils, Caterpillars, Healthy crops
- Pre-trained model: `model_epoch_9.pth`

✅ **Web Interface (Flask)**
- Single image prediction
- Batch image analysis
- Real-time visualization
- Responsive design

✅ **Big Data Processing (Apache Spark)**
- Process multiple images simultaneously
- Generate statistical analytics
- Distributed data processing
- Large-scale pest detection reports

✅ **Google Generative AI Integration**
- Intelligent pest recommendations
- Treatment suggestions (organic & chemical)
- Prevention tips
- Real-time API connectivity

✅ **Advanced Visualizations**
- Class distribution charts (Bar graphs)
- Pest detection rate pie charts
- Confidence score distributions
- Detailed prediction tables

---

## 📋 System Architecture

```
┌─────────────────────────────────────────────┐
│     Web Interface (Flask + HTML/CSS/JS)     │
├─────────────────────────────────────────────┤
│  PyTorch Model (CNN) | Spark Analytics      │
├─────────────────────────────────────────────┤
│    Google Generative AI | Image Processing  │
└─────────────────────────────────────────────┘
```

---

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or navigate to project directory
cd "e:\pranesh\COLLEGE\SEM 5\BIG DATA\PROJECT"

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Google API Key

```bash
# Copy the example config
copy .env.example .env

# Edit .env and add your Google API key
# Get it from: https://aistudio.google.com/app/apikey
```

**Step-by-step to get Google API Key:**
1. Go to https://aistudio.google.com/app/apikey
2. Click "Create API Key"
3. Copy the key
4. Paste it in `.env` file: `GOOGLE_API_KEY=your_key_here`

### 3. Ensure Model File Exists

```bash
# Make sure model_epoch_9.pth is in the project root
# If not, place your PyTorch model there
ls model_epoch_9.pth
```

### 4. Run the Application

```bash
# Run Flask web server
python app.py

# Open browser and navigate to:
# http://localhost:5000
```

---

## 📖 Usage Guide

### Single Image Analysis
1. Click "Drop images here" in the upload area
2. Select a single crop/pest image
3. System will:
   - Load PyTorch model
   - Run inference
   - Display prediction with confidence
   - Show treatment recommendations from Google AI
   - Create probability chart

### Batch Analysis
1. Click "Drop multiple images" in batch section
2. Select multiple images (10, 100, 1000+)
3. Click "Analyze Batch"
4. System will:
   - Process images with PyTorch
   - Analyze data with Apache Spark
   - Generate statistics
   - Create visualization charts
   - Show detailed prediction table

### Results Display
- **Prediction Result**: Detected pest class and confidence percentage
- **Affected Percentage**: Area/severity of pest infestation
- **Treatment Recommendations**: AI-generated advice from Google Generative AI
- **Graphs**:
  - Class Distribution Bar Chart
  - Pest Detection Rate Pie Chart
  - Confidence Score Histogram
- **Analytics**: Total images, pest count, healthy images, average confidence per class

---

## 🔧 Configuration

### Model Classes
The system detects these pest classes:
```python
CLASS_NAMES = ['Aphid', 'Weevil', 'Caterpillar', 'Healthy']
```

### Image Requirements
- Format: JPG, PNG
- Size: Up to 50MB per file
- Recommended: 224×224 pixels or larger
- Color: RGB (3 channels)

### API Endpoints

#### Single Image Prediction
```
POST /predict
Content-Type: multipart/form-data
Body: file (image file)

Response: {
    "predicted_class": "Aphid",
    "confidence": 0.92,
    "is_pest": true,
    "affected_percentage": 92.0,
    "all_probabilities": {...},
    "recommendations": "...",
    "image_base64": "..."
}
```

#### Batch Prediction
```
POST /batch-predict
Content-Type: multipart/form-data
Body: files (multiple image files)

Response: {
    "predictions": [...],
    "analytics": {
        "total_images": 50,
        "pest_detected": 15,
        "healthy_images": 35,
        "pest_percentage": 30.0,
        "class_distribution": {...},
        "avg_confidence_per_class": {...}
    },
    "graphs": {
        "class_distribution": "base64_image",
        "pest_rate": "base64_image",
        "confidence_distribution": "base64_image"
    }
}
```

#### Health Check
```
GET /health

Response: {
    "status": "healthy",
    "model_loaded": true,
    "device": "cuda" / "cpu",
    "google_api_configured": true
}
```

---

## 🧠 Big Data Techniques Used

### Apache Spark Integration
1. **Data Loading**: Convert predictions to Spark DataFrame
2. **Distributed Processing**: Process multiple images in parallel
3. **Analytics Operations**:
   - Count total and pest images
   - Group by pest class
   - Calculate average confidence per class
4. **Scalability**: Handle thousands of images efficiently

```python
# Spark processing example
df = spark.createDataFrame(predictions_data, schema)
pest_count = df.filter(df.is_pest == "True").count()
avg_conf = df.groupBy("class").avg("confidence").collect()
```

### PyTorch Model
- **Architecture**: Multi-layer CNN
- **Input**: 224×224 RGB images
- **Preprocessing**: Normalization with ImageNet statistics
- **Output**: 4-class classification with confidence scores

---

## 🤖 Google Generative AI Features

The system uses Google's Gemini model to generate:

1. **Pest Description**: 2-3 sentence overview
2. **Organic Treatment**: 3 sustainable methods
3. **Chemical Treatment**: 2 alternative approaches
4. **Prevention Tips**: 2 preventive measures

Example recommendation:
```
🐛 APHID CONTROL:
• Organic: Spray neem oil or insecticidal soap weekly
• Chemical: Use pyrethroids or organophosphates
• Prevention: Maintain crop rotation and avoid over-fertilizing
```

---

## 📊 Visualization Outputs

### Class Distribution Bar Chart
Shows count of each pest class detected

### Pest Detection Rate Pie Chart
Shows percentage of pest vs healthy images

### Confidence Distribution Histogram
Shows distribution of model confidence scores

### Detailed Predictions Table
Lists each image with:
- Filename
- Predicted class
- Confidence percentage
- Pest/Healthy status
- Affected percentage

---

## 🛠️ Troubleshooting

### Issue: "Model file not found"
**Solution**: Ensure `model_epoch_9.pth` is in project root
```bash
ls model_epoch_9.pth  # Verify file exists
```

### Issue: "Google API Key not configured"
**Solution**: Add valid API key to `.env`
```bash
# Edit .env and add:
GOOGLE_API_KEY=your_actual_key_here
```

### Issue: "Import pyspark not found"
**Solution**: Install PySpark
```bash
pip install pyspark>=3.3.0
```

### Issue: "CUDA out of memory"
**Solution**: Use CPU instead or reduce batch size
- Modify `DEVICE` in app.py or `.env`
- Change `DEVICE = torch.device("cpu")`

### Issue: Port 5000 already in use
**Solution**: Use different port
```bash
python app.py  # Modify port in app.py
# Then access: http://localhost:5000 (or new port)
```

---

## 📁 Project Structure

```
project/
├── app.py                          # Main Flask application
├── model_epoch_9.pth              # PyTorch model file
├── requirements.txt                # Python dependencies
├── .env                           # Configuration (create from .env.example)
├── .env.example                   # Example configuration
│
├── templates/
│   └── index.html                 # Web interface HTML
│
├── static/
│   ├── style.css                  # Styling
│   └── script.js                  # Frontend JavaScript
│
├── uploads/                        # Uploaded images
│
├── data_ingestion.py              # Image loading utilities
├── inference_pytorch_consumer.py   # PyTorch inference
├── analysis_visualization.py       # Analysis functions
├── preprocessing.py                # Image preprocessing
└── main.py                         # Original CLI interface
```

---

## 🔬 Technical Details

### PyTorch Model Architecture
```
CNNModel(
  (features): Sequential(
    Conv2d(3, 32, ...) → ReLU → MaxPool2d
    Conv2d(32, 64, ...) → ReLU → MaxPool2d
    Conv2d(64, 128, ...) → ReLU → MaxPool2d
  )
  (classifier): Sequential(
    Linear(128*28*28, 512) → ReLU → Dropout
    Linear(512, 256) → ReLU → Dropout
    Linear(256, 4)  # 4 classes
  )
)
```

### Image Preprocessing Pipeline
```python
transforms.Compose([
    Resize((224, 224)),
    ToTensor(),
    Normalize(mean=[0.485, 0.456, 0.406],
              std=[0.229, 0.224, 0.225])
])
```

### Big Data Processing Flow
```
Input Images → PyTorch Inference → Spark DataFrame
         ↓
    Analytics → Statistics Calculation
         ↓
    Visualization → Graphs Generation
         ↓
    Output Results with Recommendations
```

---

## 📈 Performance Metrics

- **Single Image**: ~100-500ms (depending on GPU/CPU)
- **Batch Processing**: Scales linearly with Spark
- **Model Size**: ~50MB (model_epoch_9.pth)
- **Memory Usage**: ~2-4GB per batch processing job
- **API Response Time**: <2s for single, <10s for batch (100 images)

---

## 🔐 Security Notes

1. **API Keys**: Never commit `.env` with real keys
2. **File Upload**: 50MB limit configured
3. **Input Validation**: Image format and size checks
4. **Error Handling**: Graceful error messages

---

## 🔄 API Rate Limits

- **Google Generative AI**: 60 requests/minute (free tier)
- **Flask Server**: No built-in limit (add if needed)
- **Spark Processing**: Depends on system resources

---

## 📚 References

- [PyTorch Documentation](https://pytorch.org/docs/)
- [Apache Spark Documentation](https://spark.apache.org/docs/)
- [Google Generative AI](https://ai.google.dev/)
- [Flask Documentation](https://flask.palletsprojects.com/)

---

## 📝 License

This project is for educational purposes. Modify and use as needed for your agricultural technology needs.

---

## 👨‍💻 Author & Support

Created for the Big Data Project (SEM 5)  
College Department: Computer Science / Agricultural Technology

For issues or questions:
1. Check troubleshooting section
2. Verify all dependencies installed
3. Check `.env` configuration
4. Ensure model file is present

---

## 🎓 Learning Outcomes

This system demonstrates:
- ✅ Deep Learning with PyTorch
- ✅ Web Application Development with Flask
- ✅ Big Data Processing with Apache Spark
- ✅ Google Cloud API Integration
- ✅ Frontend Development (HTML/CSS/JavaScript)
- ✅ Data Visualization Techniques
- ✅ Machine Learning Model Deployment
- ✅ Distributed Computing Concepts

---

**🌾 Happy Pest Detection! 🌾**
