# 💧 HydroGuard: Smart Water Potability & Risk Assessment Platform

HydroGuard is an end-to-end, machine-learning-powered web application designed to analyze physical and chemical water properties and predict potability. Using a **Random Forest Classifier** trained on realistic analytical indicators, HydroGuard provides real-time potability assessments, safety risk levels, and prediction confidence margins via a premium glassmorphic dashboard.

---

## 📊 System Architecture & Pipeline

The system is split into two primary components: the **Offline Machine Learning Pipeline** and the **Online Web Inference Pipeline**. Below is a visual representation of how data flows through the application:

```mermaid
graph TD
    subgraph Offline ML Pipeline [train_model.py]
        A[(water_quality.csv)] -->|Load Dataset| B[Impute Missing Values with Mean]
        B -->|Feature Extraction| C[Split Dataset: 80% Train / 20% Test]
        C -->|Fit Ensemble Model| D[Train RandomForestClassifier]
        D -->|Save Weights| E[model.pkl]
    end

    subgraph Online Inference Pipeline [app.py]
        E -.->|Load Model on Startup| F[Model Engine]
        G[User Inputs / Dynamic Presets] -->|POST /predict| H[Construct 1-row Pandas DataFrame]
        F -->|Execute Inference| I[Compute Potability & Confidence]
        H --> I
        I --> J{Class Prediction}
        J -->|Class 0| K[Safe for Drinking / Low Risk]
        J -->|Class 1| L[Unsafe Water / High Risk]
        I --> M[Calculate Probability Percentage]
        K --> N[Render result.html Dashboard]
        L --> N
        M --> N
    end

    classDef default fill:#0f172a,stroke:#334155,stroke-width:1px,color:#f8fafc;
    classDef offline fill:#1e1b4b,stroke:#818cf8,stroke-width:2px,color:#f8fafc;
    classDef online fill:#0c4a6e,stroke:#38bdf8,stroke-width:2px,color:#f8fafc;
    
    class A,B,C,D,E offline;
    class F,G,H,I,J,K,L,M,N online;
```

---

## 🌟 Key Features

- **AI-Powered Analysis**: Employs a robust `RandomForestClassifier` trained to evaluate nine critical water quality features.
- **Interactive Water Presets**: Instantly pre-fill input metrics with one-click configurations representing **Pristine Mountain Spring** (Safe), **Standard Tap Water** (Safe), or **Contaminated Industrial Runoff** (Unsafe).
- **Interactive Parameters**: Responsive numerical fields styled in a clean multi-column grid, accompanied by informational tooltips defining the scientific significance of each parameter.
- **Real-Time Dynamic Indicators**: Displays safety potability levels with high-contrast, color-coded status banners (Safe checkmarks vs. Hazard warnings) alongside a confidence bar.
- **Lightweight & Modular Codebase**: Separate training and server pipelines, clean separation of concerns, and fully optimized layouts.

---

## 🛠️ Architecture & Technology Stack

- **Backend Logic**: Python 3.13+, Flask
- **Machine Learning**: Scikit-Learn, Joblib
- **Data Engineering**: Pandas, NumPy
- **Frontend & Interface**: HTML5, Vanilla CSS3 (custom responsive grid, CSS variables, and modern glassmorphism components)
- **Dataset**: `water_quality.csv` (comprehensive environmental monitoring records)

---

## 📐 Water Quality Indicators & Reference Ranges

The predictive model assesses the following nine metrics:

| Indicator | Metric Unit | Standard Safe Range | Description |
| :--- | :--- | :--- | :--- |
| **pH Level** | pH Scale | 6.5 – 8.5 | Assesses the acid-base balance of the sample. |
| **Hardness** | mg/L | 50 – 250 mg/L | Evaluates the concentration of dissolved Calcium & Magnesium minerals. |
| **Solids** | ppm | < 25,000 ppm | Total Dissolved Solids (TDS); indicates total mineralization. |
| **Chloramines** | ppm | < 4.0 ppm | Measure of chlorine compounds used for disinfection. |
| **Sulfate** | mg/L | < 250 mg/L | Naturally occurring mineral substance; excessive levels affect taste. |
| **Conductivity** | μS/cm | 100 – 1000 μS/cm | Electrical conductivity; measures dissolved ions and salts. |
| **Organic Carbon** | ppm | < 10 ppm | Total Organic Carbon (TOC); represents biological matter load. |
| **Trihalomethanes**| μg/L | < 80 μg/L | Chlorination chemical byproducts; high levels pose chronic health risks. |
| **Turbidity** | NTU | < 5.0 NTU | Clarity of the water; assesses suspended particles blockages. |

---

## 🚀 Getting Started & Installation

To run HydroGuard on your local machine, ensure you have Python 3.10+ installed.

### 1. Clone or Extract the Project
Extract the exported `water_quality_project.zip` file to your workspace:
```bash
cd water_quality_project
```

### 2. Set Up a Virtual Environment (Recommended)
Set up a localized python environment to manage packages safely:
```bash
# Create venv
python -m venv venv

# Activate venv (Windows PowerShell)
.\venv\Scripts\activate

# Activate venv (macOS/Linux)
source venv/bin/activate
```

### 3. Install Dependencies
Install scikit-learn, pandas, numpy, and flask using the requirements file:
```bash
pip install -r requirements.txt
```

### 4. Train the Model (Optional)
The pre-trained model is saved inside `model.pkl`. However, if you update the `water_quality.csv` dataset or want to retrain the classifier locally, run:
```bash
python train_model.py
```
*Expected Output: `Model trained and saved!`*

### 5. Launch the Web Application
Start the Flask local development server:
```bash
python app.py
```

### 6. Access the Application
Open your web browser and navigate to:
👉 **[http://127.0.0.1:5000](http://127.0.0.1:5000)**

---

## 📁 Project Directory Structure

```text
water_quality_project/
│
├── static/
│   └── style.css            # Custom glassmorphic styling system & responsive layout
│
├── templates/
│   ├── index.html           # Main input dashboard & interactive presets
│   └── result.html          # Safety output page & prediction confidence gauges
│
├── app.py                   # Flask server backend & ML model inference engine
├── train_model.py           # Model training and serialization script
├── requirements.txt         # Project package requirements list
├── water_quality.csv        # Environmental training dataset
├── model.pkl                # Serialized Random Forest classifier
└── README.md                # Platform documentation (this file)
```

---

## 🛡️ Model Details
- **Algorithm**: `RandomForestClassifier` (Ensemble Decision Trees)
- **Data Preprocessing**: Imputation of missing variables utilizing column-wise arithmetic means.
- **Train/Test Split**: 80/20 train-test ratio.
- **Probability Output**: Leverages `predict_proba` to calculate model safety certainty.

---

## 📄 License
This project is open-source and available under the MIT License.
