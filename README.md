# Sales Intelligence Platform

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://sales-intelligence-zuheer.streamlit.app/)

**Live App:** [https://sales-intelligence-zuheer.streamlit.app/](https://sales-intelligence-zuheer.streamlit.app/)

An end-to-end sales analysis, forecasting, and demand segmentation platform built for multi-market retail operations. The system leverages advanced time-series modeling (Prophet), anomaly detection algorithms (Isolation Forest and Rolling Z-Score), and customer/product demand grouping models (K-Means and PCA projection) to deliver actionable corporate business insights.

---

## 📋 Features

### 1. Interactive Enterprise Dashboard (Streamlit)
* **Sales Overview**: Interactive analysis of historical sales trends, annual performance breakdowns, regional distribution, and filter configurations with instant reset states.
* **Forecast Explorer**: Dynamic Future Sales Projections extending historical sales with Prophet time-series models. Supports category/region drilling and dynamic forecast horizon controls.
* **Anomaly Report**: Side-by-side comparison of weekly sales outliers flagged by global density (Isolation Forest) and local moving-window thresholds (Rolling Z-Score), complete with CSV exporting.
* **Product Demand Segments**: 2D PCA cluster scatter plot and centroid characteristics describing product categories, coupled with actionable stocking recommendations.

### 2. Analytical Engine (Notebook & Modules)
* **Time-Series Forecasting**: Future sales forecasting using Prophet models.
* **Anomaly Detection**: Weekly sales outlier detection comparing density clustering and rolling volatility.
* **Demand Clustering**: Sub-category groupings using standardized features (Total Sales, YoY Growth Rate, Sales Volatility, Average Order Value) mapped to K-Means centroids.

---

## 🗂️ Project Structure

```text
Sales-Intelligence-Platform/
│
├── data/                       # Dataset directory (train.csv)
├── charts/                     # Saved visualizations and graphics
├── outputs/                    # Pre-computed models, forecasting, and clustering logs
│   ├── anomalies/
│   ├── clustering/
│   └── forecasts/
│
├── streamlit_app/              # Streamlit Web Application
│   ├── app.py                  # Homepage / Main Portal
│   ├── pages/                  # Multipage Dashboard subpages
│   └── dashboard_utils/        # Styling, data loaders, and Plotly templates
│
├── utils/                      # Core analysis backend modules
│   ├── anomaly_detection.py
│   ├── clustering.py
│   ├── forecasting.py
│   ├── preprocessing.py
│   └── visualization.py
│
├── analysis.ipynb              # Complete step-by-step Jupyter analysis
├── requirements.txt            # Package dependencies
├── .gitignore                  # Git untracked settings
└── README.md                   # Enterprise documentation
```

---

## 💻 Setup & Installation

### Prerequisites
* Python 3.10 or later installed on your system.

### 1. Clone the Repository
```bash
git clone https://github.com/mohamadzuheer6-gif/Sales-Intelligence-Platform.git
cd Sales-Intelligence-Platform
```

### 2. Set Up a Virtual Environment (Optional but recommended)
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 🚀 Running the Platform

### Start the Streamlit Dashboard
To run the interactive analytics platform, execute the following command from the project root directory:
```bash
streamlit run streamlit_app/app.py
```
Open your browser and navigate to `http://127.0.0.1:8501`.

### Open the Jupyter Analysis Notebook
To walk through the underlying data cleaning, model training, and parameter configuration workflows:
```bash
jupyter notebook analysis.ipynb
```

---

## 📊 Technologies Used
* **Data Core**: Python, Pandas, NumPy
* **Visualizations**: Plotly Express, Plotly Graph Objects, Matplotlib, Seaborn
* **Modeling & ML**: Scikit-Learn (K-Means, PCA, StandardScaler, Isolation Forest), Prophet (Sales Forecasting)
* **Frontend**: Streamlit Custom HTML/CSS Cards, Inter Typography
