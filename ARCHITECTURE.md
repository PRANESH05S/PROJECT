# Smart Pest Detection System - Architecture Diagram

## System Architecture

```
┌────────────────────────────────────────────────────────────────────────┐
│                        USER INTERFACE (Web Browser)                     │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                    http://localhost:5000                        │   │
│  │  ┌─────────────────┐              ┌──────────────────────┐     │   │
│  │  │  Single Image   │              │  Batch Analysis      │     │   │
│  │  │   Upload Area   │              │   Upload Area        │     │   │
│  │  └────────┬────────┘              └──────────┬───────────┘     │   │
│  │           │                                  │                 │   │
│  │  ┌────────▼─────────────────────────────────▼─────────────┐   │   │
│  │  │       Upload Event (Drag & Drop / Click)               │   │   │
│  │  └────────┬────────────────────────────────────────────────┘   │   │
│  └───────────┼──────────────────────────────────────────────────────┘
│              │
│              │ FormData (image/images)
│              │
│    ┌─────────▼──────────────────────────────────────────────┐
│    │          FLASK WEB SERVER (Python)                     │
│    │                                                        │
│    │  Port 5000                                             │
│    │  ┌──────────────────────────────────────────────────┐ │
│    │  │  API Endpoints:                                  │ │
│    │  │  • POST /predict (Single)                       │ │
│    │  │  • POST /batch-predict (Batch)                  │ │
│    │  │  • GET /health                                  │ │
│    │  │  • GET / (Web Interface)                        │ │
│    │  └──────────────────────────────────────────────────┘ │
│    │                      │                                 │
│    │    ┌─────────────────┼──────────────────┐            │
│    │    │                 │                  │            │
│    │    ▼                 ▼                  ▼            │
│    │ ┌──────────┐    ┌──────────┐    ┌──────────────┐   │
│    │ │ PyTorch  │    │ Apache   │    │ Google Gen   │   │
│    │ │  Model   │    │  Spark   │    │ AI (Gemini)  │   │
│    │ │          │    │          │    │              │   │
│    │ │ CNN      │    │ Big Data │    │ Recommend    │   │
│    │ │ (GPU/CPU)│    │ Analytics│    │ -ations     │   │
│    │ └──────────┘    └──────────┘    └──────────────┘   │
│    │       │              │                  │            │
│    │       │ Inference    │ Processing       │ API Call   │
│    │       │              │                  │            │
│    │       ▼              ▼                  ▼            │
│    │    ┌─────────────────────────────────────────────┐  │
│    │    │        Prediction Results JSON             │  │
│    │    │  - Class, Confidence, Affected %          │  │
│    │    │  - All probabilities                       │  │
│    │    │  - AI Recommendations                      │  │
│    │    └─────────────────────────────────────────────┘  │
│    └──────────────────────┬──────────────────────────────┘
│                           │
│       ┌───────────────────┼────────────────────┐
│       │ JSON Response      │ Visualization Data │
│       │                    │                    │
│       ▼                    ▼                    ▼
│    ┌──────────┐     ┌──────────────┐    ┌──────────────┐
│    │   Image  │     │  Statistics  │    │    Graphs    │
│    │ (Base64) │     │  Analytics   │    │  (Base64)    │
│    └───┬──────┘     └──────┬───────┘    └──────┬───────┘
│        │                   │                   │
│        └───────────────────┼───────────────────┘
│                            │
│        ┌───────────────────▼──────────────────┐
│        │   Display Results to User            │
│        │   - Prediction box                   │
│        │   - Probability chart                │
│        │   - Recommendations                  │
│        │   - Graphs & Statistics              │
│        └────────────────────────────────────────┘
│
└──────────────────────────────────────────────────────────────────────┘
```

---

## Data Flow - Single Image

```
User Interface
    │
    │ Select Image
    ▼
File Input
    │
    │ Image File (JPG/PNG)
    ▼
Form Data (multipart)
    │
    │ HTTP POST /predict
    ▼
Flask Server
    │
    ├─► Save file to uploads/
    │
    ├─► Load PyTorch Model
    │   └─► model_epoch_9.pth
    │
    ├─► Preprocess Image
    │   ├─► Resize (224×224)
    │   ├─► Convert to Tensor
    │   └─► Normalize
    │
    ├─► Run Inference
    │   ├─► GPU/CPU Processing
    │   ├─► Get output logits
    │   └─► Softmax probabilities
    │
    ├─► Get Recommendations
    │   ├─► Call Google API
    │   └─► Or use generic recommendations
    │
    └─► Return JSON Response
        ├─► predicted_class
        ├─► confidence
        ├─► all_probabilities
        ├─► image_base64
        └─► recommendations
            │
            ▼ JavaScript/Chart.js
        Display Results
```

---

## Data Flow - Batch Analysis

```
User Interface
    │
    │ Select Multiple Images
    ▼
File Input (Multiple)
    │
    │ Image Files (2-1000+)
    ▼
Form Data (multipart)
    │
    │ HTTP POST /batch-predict
    ▼
Flask Server
    │
    ├─► For Each Image:
    │   ├─► Save file
    │   ├─► Run PyTorch inference
    │   └─► Collect prediction
    │
    ├─► Create Spark DataFrame
    │   └─► Rows: [filename, class, confidence, is_pest, timestamp]
    │
    ├─► Apache Spark Processing
    │   ├─► Count total images
    │   ├─► Count pest images
    │   ├─► Group by class
    │   ├─► Calculate averages
    │   └─► Generate statistics
    │
    ├─► Create Visualizations
    │   ├─► Class Distribution (Bar)
    │   ├─► Pest Rate (Pie)
    │   ├─► Confidence Distribution (Histogram)
    │   └─► Convert to Base64
    │
    └─► Return JSON Response
        ├─► predictions: [...]
        ├─► analytics: {stats}
        └─► graphs: {charts}
            │
            ▼ JavaScript/HTML
        Display Dashboard
```

---

## Component Interactions

```
┌─────────────────────────────────────────────────────────┐
│             SMART PEST DETECTION SYSTEM                 │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  ┌──────────────┐     ┌──────────────┐                │
│  │   Flask App  │◄───►│ Image Upload │                │
│  │   (app.py)   │     │   Handler    │                │
│  └──────┬───────┘     └──────────────┘                │
│         │                                              │
│         ├─────────────────────┬──────────────────┐    │
│         │                     │                  │    │
│         ▼                     ▼                  ▼    │
│   ┌──────────────┐   ┌─────────────┐   ┌─────────┐   │
│   │  PyTorch     │   │  Apache     │   │ Google  │   │
│   │  Model       │   │  Spark      │   │ API     │   │
│   │              │   │             │   │         │   │
│   │ • Load model │   │ • DataFrame │   │ • Chat  │   │
│   │ • Inference  │   │ • Analytics │   │ • Recs  │   │
│   │ • Predict    │   │ • Process   │   │ • AI    │   │
│   └──────┬───────┘   └────────┬────┘   └────┬────┘   │
│          │                    │             │        │
│          └────────┬───────────┴─────────────┘        │
│                   │                                  │
│                   ▼                                  │
│            ┌──────────────┐                         │
│            │  Results     │                         │
│            │  Generation  │                         │
│            │              │                         │
│            │ • Predictions│                         │
│            │ • Charts     │                         │
│            │ • JSON       │                         │
│            └──────┬───────┘                         │
│                   │                                  │
│                   ▼                                  │
│         ┌────────────────────┐                      │
│         │ Response to Client  │                      │
│         │                     │                      │
│         │ JSON + Base64       │                      │
│         │ Images/Charts       │                      │
│         └────────────────────┘                      │
│                   │                                  │
│                   ▼                                  │
│         ┌────────────────────┐                      │
│         │  Web Interface     │                      │
│         │  Display Results   │                      │
│         └────────────────────┘                      │
│                                                     │
└─────────────────────────────────────────────────────┘
```

---

## Processing Pipeline

```
IMAGE INPUT
    │
    ├─────────────────────────────────┐
    │                                 │
    ▼                                 ▼
SINGLE IMAGE                   BATCH IMAGES
    │                                 │
    ├─► Save File                    ├─► Save Files
    │                                │
    └─► PyTorch Inference            └─► PyTorch Inference
        │                                (Sequential)
        │                                │
        ├─► Model Loading             ├─► DataFrame Creation
        │   (once per session)         │   (Spark)
        │                              │
        ├─► Image Preprocessing        ├─► Batch Analytics
        │                              │   (Spark)
        ├─► Forward Pass               │
        │   (GPU/CPU)                  ├─► Generate Charts
        │                              │
        ├─► Softmax Activation         └─► Combine Results
        │
        ├─► Get Probabilities
        │
        ├─► Find Max Class
        │
        ├─► Get Recommendations
        │   (Google API)
        │
        └─► Format Response (JSON)
                │
                ▼
            RESULTS
            (Single/Batch)
```

---

## Class Architecture

```
app.py:
├── Flask App Initialization
├── Routes
│   ├── index() → return HTML
│   ├── predict() → process single image
│   ├── batch_predict() → process batch
│   └── health() → system status
├── PyTorch Components
│   ├── CNNModel (class definition)
│   ├── Model Loading
│   ├── Inference Function
│   └── Preprocessing Pipeline
├── Spark Components
│   ├── Spark Session
│   ├── DataFrame Operations
│   └── Analytics Functions
├── Visualization Components
│   ├── Chart Generation
│   ├── Image to Base64
│   └── Graph Creation
└── API Integration
    └── Google Generative AI
```

---

## File Upload & Processing

```
Browser
  │
  ├─ Drag & Drop / Click Select
  │
  ▼
JavaScript (script.js)
  │
  ├─ Validate File Type (JPG/PNG)
  ├─ Validate File Size (< 50MB)
  ├─ Create FormData
  │
  ▼
HTTP Request
  │
  ├─ Content-Type: multipart/form-data
  ├─ Body: File Binary
  │
  ▼
Flask Server (/predict or /batch-predict)
  │
  ├─ Receive File
  ├─ Save to uploads/ folder
  ├─ Validate again
  │
  ├─► Single: Process immediately
  │   └─► Return results
  │
  └─► Batch: Process all files
      ├─► PyTorch inference (each)
      ├─► Spark DataFrame
      ├─► Analytics
      ├─► Visualization
      └─► Return combined results
          │
          ▼
      JSON Response (with Base64 images)
          │
          ▼
      Browser JavaScript
          │
          ├─ Parse JSON
          ├─ Decode Base64 images
          ├─ Create Charts
          ├─ Populate Tables
          │
          ▼
      Display Results
```

---

## Database-Like Flow (Spark)

```
Predictions Array
├─ [Image1] → Prediction1
├─ [Image2] → Prediction2
├─ [Image3] → Prediction3
└─ [ImageN] → PredictionN
    │
    ▼
Spark DataFrame
┌─────────────┬──────────────┬────────────┬──────────┐
│ filename    │ class        │ confidence │ is_pest  │
├─────────────┼──────────────┼────────────┼──────────┤
│ pest1.jpg   │ Aphid        │ 0.95       │ True     │
│ crop2.jpg   │ Healthy      │ 0.98       │ False    │
│ pest3.jpg   │ Weevil       │ 0.87       │ True     │
│ crop4.jpg   │ Healthy      │ 0.99       │ False    │
└─────────────┴──────────────┴────────────┴──────────┘
    │
    ├─ GroupBy("class") → Count
    ├─ GroupBy("class") → Avg(confidence)
    ├─ Filter(is_pest) → Count
    └─ Aggregate → Statistics
        │
        ▼
    Analytics Dictionary
    ├─ total_images: 4
    ├─ pest_detected: 2
    ├─ healthy_images: 2
    ├─ pest_percentage: 50.0
    ├─ class_distribution: {Aphid: 1, Weevil: 1, Healthy: 2}
    └─ avg_confidence: {Aphid: 0.95, Weevil: 0.87, Healthy: 0.985}
```

---

## Error Handling Flow

```
User Request
    │
    ▼
Input Validation
    ├─ File exists? ───NO──► Return Error 400
    ├─ File type? ────NO──► Return Error 400
    ├─ File size? ────NO──► Return Error 413
    └─ YES
        │
        ▼
    Model Loading
        ├─ Model exists? ─NO──► Return Error 500
        ├─ Model valid? ──NO──► Return Error 500
        └─ YES
            │
            ▼
        Inference
            ├─ Memory available? NO──► Return Error 500
            ├─ Device working? ──NO──► Return Error 500
            └─ YES
                │
                ▼
            API Call (Optional)
                ├─ Internet? ──NO──► Use fallback
                ├─ API Key? ───NO──► Use fallback
                └─ YES
                    │
                    ▼
            Success Response (200)
```

---

## Technology Stack Visualization

```
┌──────────────────────────────────────────────────────┐
│           Application Layer (Flask)                  │
│  - Web server, routing, request handling             │
└──────────────────────────────────────────────────────┘
          │              │              │
          ▼              ▼              ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│  PyTorch     │ │  Apache      │ │  Google      │
│  Deep Learn  │ │  Spark       │ │  Generative  │
│              │ │              │ │  AI          │
│ • CNN Model  │ │ • DataFrame  │ │ • Gemini     │
│ • GPU/CPU    │ │ • Analytics  │ │ • API        │
└──────────────┘ └──────────────┘ └──────────────┘
          │              │              │
          └──────────────┼──────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────┐
│        Data Processing & Visualization               │
│ - Image processing, charts, JSON generation          │
└──────────────────────────────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────┐
│          Frontend Layer (HTML/CSS/JS)                │
│  - Web interface, charts, user interactions          │
└──────────────────────────────────────────────────────┘
```

---

**System Architecture Complete!** 🎉

This architecture supports:
- ✅ Real-time single image analysis
- ✅ Batch processing for big data
- ✅ AI-powered recommendations
- ✅ Beautiful visualizations
- ✅ Scalable design
