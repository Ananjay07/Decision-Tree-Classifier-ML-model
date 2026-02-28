# 🩸 AI Diabetes Intelligence System

A premium, real-time clinical risk assessment application powered by Machine Learning. This system predicts the likelihood of diabetes based on four key clinical markers using a Decision Tree Classifier.

## ✨ Features

- **🎯 Precision Risk Model**: Uses a Decision Tree model trained on clinical distributions for Glucose, BMI, Age, and Blood Pressure.
- **💎 Premium UI**: Modern "Glassmorphism" interface built with Gradio, featuring smooth gradients and micro-animations.
- **⚡ Real-time Analysis**: Instantaneous risk score updates as you adjust input sliders.
- **📄 Professional Reporting**: Generate and download a detailed clinical PDF report of the analysis results.

## 🛠️ Technology Stack

- **Python**: Core logic and model training.
- **Scikit-Learn**: Machine Learning model (Decision Tree).
- **Gradio**: High-end user interface.
- **ReportLab**: Professional PDF report generation.
- **Pandas/NumPy**: Data manipulation and synthetic dataset generation.

## 🚀 Getting Started

### Prerequisites

Ensure you have Python installed, then install the required dependencies:

```bash
pip install gradio joblib pandas scikit-learn reportlab
```

### 1. Train the Model
First, generate the synthetic clinical dataset and train the AI model:

```bash
python train_model.py
```

### 2. Launch the Application
Start the interactive dashboard:

```bash
python app.py
```

The application will be available at `http://127.0.0.1:7860` (or the local URL provided in your terminal).

## 📊 Feature Definitions

| Feature | Unit | Description |
| :--- | :--- | :--- |
| **Glucose** | mg/dL | Plasma glucose concentration. |
| **BMI** | kg/m² | Body Mass Index (Weight/Height²). |
| **Age** | Years | Patient age range (21-81). |
| **Blood Pressure**| mm Hg | Diastolic blood pressure. |

## ⚖️ Disclaimer

*This application is a demonstration of AI in healthcare and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of a physician or other qualified health provider with any questions regarding a medical condition.*
