# 🌾 Smart Pest Detection System - Quick Reference Card

## 🚀 Quick Start (3 Steps)

```bash
# Step 1: Install
setup.bat              # Windows
./setup.sh            # Mac/Linux

# Step 2: Configure
Edit .env file with your Google API key from:
https://aistudio.google.com/app/apikey

# Step 3: Run
run.bat               # Windows
./run.sh             # Mac/Linux
# Open: http://localhost:5000
```

---

## 📁 Key Files

| File | Purpose |
|------|---------|
| `app.py` | Main Flask application |
| `model_epoch_9.pth` | PyTorch model (required) |
| `.env` | Configuration (create from .env.example) |
| `templates/index.html` | Web interface |
| `static/style.css` | Styling |
| `static/script.js` | JavaScript logic |

---

## 🎯 Features at a Glance

### Single Image Analysis
1. Upload image → Wait → See results instantly
2. Get: Pest type, Confidence %, AI recommendations
3. Time: ~1 second

### Batch Analysis
1. Upload 10-100 images → Click "Analyze Batch"
2. Get: Statistics, Charts, Detailed table
3. Uses Apache Spark for big data processing
4. Time: 10-60 seconds

---

## 📊 What You Get

```
✅ Pest Classification (4 types)
✅ Confidence Scores
✅ Treatment Recommendations (AI-generated)
✅ Statistical Analysis
✅ Beautiful Graphs
✅ Detailed Reports
```

---

## 🔧 Troubleshooting

| Problem | Solution |
|---------|----------|
| Model not found | Place `model_epoch_9.pth` in project root |
| API key error | Add real key to `.env` |
| Port in use | Change port in `app.py` |
| Import errors | Run: `pip install -r requirements.txt` |
| GPU issues | Change `DEVICE=cpu` in `.env` |

---

## 🌐 Web Interface Navigation

**Home Page:**
- Drag & drop upload area
- Batch analysis section
- Instructions

**Single Image Results:**
- Uploaded image
- Pest type detected
- Confidence percentage
- Affected area percentage
- Probability chart
- AI recommendations

**Batch Results:**
- Statistics cards (total, pest, healthy, %)
- 3 analysis charts
- Detailed predictions table
- Average confidence per class

---

## 💾 How to Save Results

### From Web Interface:
1. **Screenshot**: Press Ctrl+Print Screen
2. **Save Image**: Right-click graph → Save As
3. **Export Table**: Copy-paste from page
4. **PDF**: Press Ctrl+P → Save as PDF

### From Code:
```python
# Add to app.py to auto-save results
import json
with open('results.json', 'w') as f:
    json.dump(results, f)
```

---

## 📱 System Requirements

- Python 3.8+
- 4GB RAM minimum
- 10GB disk space
- Internet connection
- Port 5000 available

---

## 🔑 API Endpoints

```
GET  /                    → Web interface
POST /predict             → Single image prediction
POST /batch-predict       → Batch analysis
GET  /health             → System status
```

---

## 🎓 Technology Used

- **Backend**: Flask
- **ML**: PyTorch (CNN model)
- **Big Data**: Apache Spark
- **AI**: Google Generative AI
- **Frontend**: HTML/CSS/JavaScript
- **Charts**: Chart.js

---

## 📖 Documentation Files

- `README.md` - Full documentation
- `GUIDE.md` - Step-by-step guide
- `PROJECT_SUMMARY.md` - Project overview
- `DEPLOYMENT_CHECKLIST.md` - Setup verification

---

## ⚙️ Configuration

### .env File Variables
```
GOOGLE_API_KEY=your_api_key_here
FLASK_ENV=development
MODEL_PATH=model_epoch_9.pth
DEVICE=cuda (or cpu)
MAX_UPLOAD_SIZE_MB=50
```

---

## 🐛 Debug Mode

To see detailed errors:
```python
# In app.py, change:
app.run(debug=True)  # Already enabled
# Restart to see detailed error messages
```

---

## 📊 Example Results

### Single Image:
```
Pest: Aphid
Confidence: 92.3%
Affected: 92.3%
Recommendation: Spray neem oil or insecticidal soap
```

### Batch (100 images):
```
Total: 100
Pest: 25 (25%)
Healthy: 75 (75%)
Graphs: 3 visualization charts
Table: All 100 predictions listed
```

---

## 🔄 Common Workflows

### Farmer Workflow:
1. Take photos of crop
2. Upload batch to web app
3. Get pest analysis
4. Follow recommendations
5. Treat if needed

### Researcher Workflow:
1. Prepare dataset
2. Batch upload all images
3. Export statistics
4. Analyze results
5. Generate report

### Integration Workflow:
1. Call `/predict` API
2. Send image file
3. Get JSON response
4. Parse results
5. Use in application

---

## 🚨 Common Errors & Fixes

```
❌ ModuleNotFoundError: No module named 'flask'
✅ Fix: pip install -r requirements.txt

❌ FileNotFoundError: model_epoch_9.pth
✅ Fix: Place model in project root

❌ google.api_core.exceptions.InvalidArgument
✅ Fix: Check Google API key in .env

❌ Address already in use
✅ Fix: Change port or close other app

❌ CUDA out of memory
✅ Fix: Set DEVICE=cpu in .env
```

---

## 📞 Support Resources

- **Python**: https://python.org
- **PyTorch**: https://pytorch.org
- **Spark**: https://spark.apache.org
- **Google AI**: https://ai.google.dev
- **Flask**: https://flask.palletsprojects.com

---

## ⏱️ Performance Expectations

| Operation | Time |
|-----------|------|
| App startup | 3-5 seconds |
| Single prediction | 100-500ms |
| Batch (10 images) | 2-3 seconds |
| Batch (100 images) | 10-15 seconds |
| Batch (1000 images) | 60-120 seconds |

---

## 🎯 Next Steps After Deployment

1. ✅ Test with sample images
2. ✅ Train custom model with your data
3. ✅ Deploy to cloud (Heroku, AWS, Google Cloud)
4. ✅ Add database for history
5. ✅ Create mobile app

---

## 📝 Checklist Before Use

- [ ] Python 3.8+ installed
- [ ] setup.bat/sh run successfully
- [ ] model_epoch_9.pth in root folder
- [ ] .env file with Google API key
- [ ] run.bat/sh executes without errors
- [ ] http://localhost:5000 loads in browser
- [ ] Test image uploads work

---

## 🌾 You're Ready!

Everything is set up. Just run the startup script and enjoy pest detection! 🚀

**Need help?** Check documentation files or run `python verify.py`
