# 🎯 Customer Churn Prediction System

A comprehensive web-based customer churn prediction system with a beautiful dark-themed interface, machine learning model, and real-time predictions.

## 🌟 Features

- **🎨 Modern Dark Theme**: Beautiful gradient background with glassmorphism effects
- **⚡ Smooth Animations**: Fade-in effects, hover animations, and loading states
- **🧠 Machine Learning**: Random Forest classifier for accurate churn prediction
- **📱 Responsive Design**: Works perfectly on desktop and mobile devices
- **🔧 Real-time Predictions**: Instant churn probability with confidence scores
- **📊 Comprehensive Form**: All essential customer data fields
- **🛡️ Error Handling**: Graceful error messages and validation

## 📁 Project Structure

```
customer-churn-prediction/
│
├── 📄 main.py                 # Main Flask application with ML integration
├── 📄 app.py                  # Streamlit alternative (backup)
├── 📄 train_model.py          # Model training script
├── 📄 requirements.txt        # Python dependencies
├── 📄 README.md              # This file
├── 📄 WA_Fn-UseC_-Telco-Customer-Churn.csv.xls  # Training data
│
├── 📁 templates/
│   └── 📄 index.html         # Web interface with dark theme
│
└── 📁 venv/                   # Virtual environment
    ├── 📁 Scripts/
    └── 📄 pyvenv.cfg
```

## 🚀 Quick Start

### 1. Setup Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Train Model (Optional)

```bash
# Train a new model with your data
python train_model.py
```

### 3. Run the Application

```bash
# Start the Flask web server
python main.py
```

### 4. Access the Application

Open your browser and go to: `http://localhost:5000`

## 🎯 How It Works

### 1. Web Interface (`templates/index.html`)
- **Dark Theme**: Modern gradient background with glassmorphism
- **Animations**: Smooth fade-ins, slide-ins, and hover effects
- **Form Validation**: Real-time validation with visual feedback
- **Progress Indicators**: Loading spinners and progress bars
- **Responsive Design**: Mobile-friendly layout

### 2. Backend Server (`main.py`)
- **Flask Application**: Handles web requests and API endpoints
- **Model Integration**: Loads and manages the ML model
- **Data Processing**: Preprocesses input data for predictions
- **API Endpoints**:
  - `GET /` - Serves the web interface
  - `POST /predict` - Makes churn predictions
  - `GET /health` - Health check endpoint
  - `GET /model_info` - Model information

### 3. Machine Learning Model (`train_model.py`)
- **Algorithm**: Random Forest Classifier
- **Features**: Customer demographics, services, billing info
- **Training**: Automated model training and saving
- **Preprocessing**: Label encoding and data cleaning

### 4. Data Integration
- **Input Data**: Customer information from web form
- **Feature Engineering**: Automatic preprocessing
- **Prediction**: Real-time churn probability
- **Output**: Confidence scores and recommendations

## 📋 Form Fields

### Customer Information
- Customer ID
- Gender
- Senior Citizen Status
- Partner Status
- Dependents

### Service Information
- Phone Service
- Multiple Lines
- Internet Service Type
- Online Security
- Online Backup
- Device Protection
- Tech Support
- Streaming TV
- Streaming Movies

### Contract & Billing
- Contract Type
- Paperless Billing
- Payment Method
- Monthly Charges
- Total Charges
- Tenure (months)

## 🔄 API Integration

### Prediction Request
```javascript
fetch('/predict', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
    },
    body: JSON.stringify(customerData)
})
```

### Response Format
```json
{
    "prediction": "Churn" | "No Churn",
    "confidence": 0.85,
    "churn_probability": 0.85,
    "no_churn_probability": 0.15
}
```

## 🎨 Styling Features

### Color Scheme
- **Background**: Deep blue gradient (#1a1a2e to #0f3460)
- **Accent Color**: Cyan (#00d4ff)
- **Text**: White with gray variations
- **Success**: Green gradient
- **Danger**: Red gradient
- **Warning**: Yellow gradient

### Animations
- **Fade In Down**: Header animation
- **Fade In Up**: Form container
- **Slide In Left/Right**: Form fields
- **Spin**: Loading spinner
- **Progress Bar**: Prediction progress

### Interactive Elements
- **Hover Effects**: Buttons and inputs
- **Focus States**: Input field highlighting
- **Validation**: Real-time form validation
- **Loading States**: Progress indicators

## 🔧 Configuration

### Environment Variables
```bash
# Optional: Set custom port
export FLASK_PORT=8080

# Optional: Set debug mode
export FLASK_DEBUG=true
```

### Model Configuration
```python
# In main.py - adjust model parameters
model = RandomForestClassifier(
    n_estimators=100,      # Number of trees
    random_state=42,       # Reproducible results
    max_depth=10,          # Tree depth limit
    min_samples_split=5    # Minimum samples for split
)
```

## 🛠️ Troubleshooting

### Common Issues

1. **Model Not Found**
   ```bash
   python train_model.py  # Train a new model
   ```

2. **Port Already in Use**
   ```bash
   # Change port in main.py
   predictor.run(port=5001)
   ```

3. **Missing Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Template Not Found**
   ```bash
   # Ensure templates directory exists
   mkdir templates
   # Copy index.html to templates/
   ```

### Error Messages
- **"Model not loaded"**: Check if model.pkl exists
- **"Failed to connect"**: Ensure Flask server is running
- **"Invalid input"**: Check form field validation

## 📈 Future Enhancements

- [ ] Advanced ML models (XGBoost, Neural Networks)
- [ ] Data visualization dashboard
- [ ] Batch prediction uploads
- [ ] Model retraining interface
- [ ] Customer segmentation
- [ ] A/B testing framework
- [ ] Mobile app version
- [ ] API rate limiting
- [ ] User authentication
- [ ] Prediction history

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 📞 Support

For issues and questions:
- Create an issue in the repository
- Check the troubleshooting section
- Review the documentation

---

**⭐ Star this project if you find it helpful!**
