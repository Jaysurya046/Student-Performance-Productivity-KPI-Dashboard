# 🎓 Student Performance & Productivity KPI Dashboard

An AI-enabled analytics dashboard that helps students monitor and improve their academic performance through data-driven insights and machine learning predictions.

![Dashboard Preview](https://img.shields.io/badge/Status-Active-success)
![Python](https://img.shields.io/badge/Python-3.9+-blue)
![React](https://img.shields.io/badge/React-18.2-blue)
![Next.js](https://img.shields.io/badge/Next.js-14.0-black)

## 🌟 Features

### 📊 Comprehensive Analytics
- **KPI Tracking**: Monitor attendance, study hours, performance scores, and engagement metrics
- **Time-Series Trends**: Visualize performance evolution over weeks
- **Subject-wise Analysis**: Breakdown of performance across different subjects
- **Risk Assessment**: Identify students at risk with AI-powered classification

### 🤖 AI-Powered Predictions
- **Performance Prediction**: Forecast future academic scores using regression models
- **Risk Classification**: Categorize students into low/medium/high risk levels
- **Feature Importance**: Understand which factors most impact performance
- **Trend Analysis**: Detect patterns and anomalies in study behavior

### 📈 Interactive Visualizations
- Real-time charts and graphs using Chart.js
- Responsive design with TailwindCSS
- Modern glassmorphism UI
- Drill-down capabilities for detailed analysis

## 🏗️ Architecture

### Backend (Python/Flask)
- **Framework**: Flask REST API
- **Data Processing**: Pandas, NumPy
- **Machine Learning**: Scikit-learn
  - Random Forest Regressor (Performance Prediction)
  - Random Forest Classifier (Risk Assessment)
- **Visualization**: Matplotlib, Seaborn

### Frontend (React/Next.js)
- **Framework**: Next.js 14 with TypeScript
- **UI Library**: React 18
- **Styling**: TailwindCSS
- **Charts**: Chart.js with react-chartjs-2
- **Icons**: Lucide React
- **HTTP Client**: Axios

### Data Pipeline
1. **Data Generation**: Synthetic student data with realistic patterns
2. **Preprocessing**: Feature engineering and normalization
3. **EDA**: Exploratory data analysis with correlation studies
4. **Model Training**: ML models with cross-validation
5. **API Serving**: Real-time predictions via REST endpoints

## 🚀 Getting Started

### Prerequisites
- Python 3.9 or higher
- Node.js 16 or higher
- npm or yarn

### Installation

#### 1. Clone the Repository
```bash
git clone https://github.com/Jaysurya046/Student-Performance-Productivity-KPI-Dashboard.git
cd Student-Performance-Productivity-KPI-Dashboard
```

#### 2. Backend Setup
```bash
# Install Python dependencies
pip install -r requirements.txt

# Navigate to backend directory
cd backend

# Generate sample data
python data_generator.py

# Preprocess data and engineer features
python data_preprocessing.py

# Train ML models
python ml_models.py

# (Optional) Run EDA analysis
python eda_analysis.py

# Start the Flask API server
python app.py
```

The backend will run on `http://localhost:5000`

#### 3. Frontend Setup
```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start the development server
npm run dev
```

The frontend will run on `http://localhost:3000`

## 📁 Project Structure

```
Student-Performance-Productivity-KPI-Dashboard/
├── backend/
│   ├── app.py                      # Flask REST API
│   ├── data_generator.py           # Synthetic data generation
│   ├── data_preprocessing.py       # Feature engineering pipeline
│   ├── ml_models.py                # ML model training
│   ├── eda_analysis.py             # Exploratory data analysis
│   └── (generated files)
│       ├── student_data.csv        # Raw data
│       ├── processed_student_data.csv
│       ├── performance_prediction_model.pkl
│       └── risk_classification_model.pkl
├── frontend/
│   ├── pages/
│   │   ├── _app.tsx               # Next.js app wrapper
│   │   ├── _document.tsx          # Custom document
│   │   └── index.tsx              # Main dashboard page
│   ├── components/
│   │   ├── KPICard.tsx            # KPI metric cards
│   │   ├── PerformanceTrendChart.tsx
│   │   ├── StudyHoursChart.tsx
│   │   ├── RiskDistributionChart.tsx
│   │   └── AIPredictionPanel.tsx  # AI predictions interface
│   ├── services/
│   │   └── api.ts                 # API client
│   ├── styles/
│   │   └── globals.css            # Global styles
│   └── (config files)
├── requirements.txt               # Python dependencies
└── README.md
```

## 🔌 API Endpoints

### Health & Status
- `GET /api/health` - Health check

### Data Retrieval
- `GET /api/kpis` - Overall KPI metrics
- `GET /api/trends` - Time-series trends
- `GET /api/students` - Student list with summaries
- `GET /api/student/<id>` - Detailed student data
- `GET /api/subjects` - Subject-wise performance

### Analytics
- `GET /api/analytics/risk-distribution` - Risk level distribution
- `GET /api/analytics/correlations` - Correlation analysis
- `GET /api/feature-importance` - Feature importance for models

### AI Predictions
- `POST /api/predict/performance` - Predict future performance score
- `POST /api/predict/risk` - Predict risk level

## 📊 Data Metrics

The system tracks the following key metrics:

- **Attendance Percentage**: Class attendance rate
- **Daily Study Hours**: Average study time per day
- **Assignment Completion Rate**: Percentage of completed assignments
- **Quiz/Exam Scores**: Assessment performance
- **Engagement Score**: Overall engagement metric
- **Study Consistency**: Regularity of study habits
- **Performance Trend Slope**: Rate of improvement/decline

## 🤖 Machine Learning Models

### Performance Prediction Model
- **Algorithm**: Random Forest Regressor
- **Features**: Attendance, study hours, engagement, consistency, etc.
- **Output**: Predicted performance score (0-100)
- **Evaluation**: R² score, RMSE, MAE

### Risk Classification Model
- **Algorithm**: Random Forest Classifier
- **Features**: Same as performance model
- **Output**: Risk level (Low/Medium/High)
- **Evaluation**: Accuracy, Precision, Recall, F1-Score

## 🎨 UI Features

- **Modern Design**: Glassmorphism effects and gradient accents
- **Responsive Layout**: Works on desktop, tablet, and mobile
- **Interactive Charts**: Hover effects and tooltips
- **Real-time Updates**: Dynamic data fetching
- **Smooth Animations**: Micro-interactions for better UX

## 🔧 Configuration

### Backend Configuration
Edit `backend/app.py` to modify:
- API port (default: 5000)
- CORS settings
- Model parameters

### Frontend Configuration
Edit `frontend/services/api.ts` to modify:
- API base URL
- Request timeout
- Error handling

## 📝 Usage Examples

### Viewing Dashboard
1. Start both backend and frontend servers
2. Navigate to `http://localhost:3000`
3. View overall KPIs and trends
4. Filter by subject or time period
5. Check AI predictions and recommendations

### Making Predictions
Use the AI Prediction Panel to:
1. Input student metrics
2. Get performance score prediction
3. View risk level classification
4. See feature importance

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

**Jaysurya**
- GitHub: [@Jaysurya046](https://github.com/Jaysurya046)

## 🙏 Acknowledgments

- Built with Flask, React, and Next.js
- ML models powered by Scikit-learn
- UI components inspired by modern design trends

---

⭐ If you find this project helpful, please give it a star!
