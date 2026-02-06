"""
Flask REST API for Student Performance Analytics Dashboard
"""
from flask import Flask, jsonify, request
from flask_cors import CORS
import pandas as pd
import numpy as np
import joblib
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

# Global variables for data and models
df = None
performance_model = None
risk_model = None

def load_data_and_models():
    """Load processed data and trained models"""
    global df, performance_model, risk_model
    
    try:
        # Load processed data
        df = pd.read_csv('processed_student_data.csv')
        df['date'] = pd.to_datetime(df['date'])
        print("✓ Loaded processed data")
        
        # Load models
        perf_data = joblib.load('performance_prediction_model.pkl')
        performance_model = {
            'model': perf_data['model'],
            'scaler': perf_data['scaler'],
            'feature_names': perf_data['feature_names'],
            'feature_importance': perf_data['feature_importance']
        }
        print("✓ Loaded performance prediction model")
        
        risk_data = joblib.load('risk_classification_model.pkl')
        risk_model = {
            'model': risk_data['model'],
            'scaler': risk_data['scaler'],
            'feature_names': risk_data['feature_names'],
            'feature_importance': risk_data['feature_importance']
        }
        print("✓ Loaded risk classification model")
        
        return True
    except Exception as e:
        print(f"Error loading data/models: {e}")
        return False

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'data_loaded': df is not None,
        'models_loaded': performance_model is not None and risk_model is not None
    })

@app.route('/api/kpis', methods=['GET'])
def get_kpis():
    """Get overall KPI metrics"""
    if df is None:
        return jsonify({'error': 'Data not loaded'}), 500
    
    # Calculate KPIs
    kpis = {
        'attendance_percentage': round(df['attendance_percentage'].mean(), 2),
        'avg_study_hours': round(df['daily_study_hours'].mean(), 2),
        'performance_index': round(df['avg_performance_score'].mean(), 2),
        'avg_risk_score': round(df['risk_score'].mean(), 2),
        'completion_rate': round(df['assignment_completion_rate'].mean(), 2),
        'engagement_score': round(df['engagement_score'].mean(), 2),
        'total_students': int(df['student_id'].nunique()),
        'total_records': int(len(df))
    }
    
    # Risk distribution
    risk_distribution = df['risk_level'].value_counts().to_dict()
    kpis['risk_distribution'] = risk_distribution
    
    return jsonify(kpis)

@app.route('/api/trends', methods=['GET'])
def get_trends():
    """Get time-series trends"""
    if df is None:
        return jsonify({'error': 'Data not loaded'}), 500
    
    # Get query parameters
    subject = request.args.get('subject', None)
    
    # Filter by subject if specified
    data = df if subject is None else df[df['subject'] == subject]
    
    # Weekly aggregates
    weekly_trends = data.groupby('week').agg({
        'avg_performance_score': 'mean',
        'daily_study_hours': 'mean',
        'attendance_percentage': 'mean',
        'engagement_score': 'mean',
        'quiz_score': 'mean',
        'exam_score': 'mean'
    }).reset_index()
    
    # Convert to list of dicts
    trends = weekly_trends.to_dict('records')
    
    # Round values
    for trend in trends:
        for key in trend:
            if isinstance(trend[key], (float, np.floating)):
                trend[key] = round(trend[key], 2)
    
    return jsonify(trends)

@app.route('/api/students', methods=['GET'])
def get_students():
    """Get student list with summary metrics"""
    if df is None:
        return jsonify({'error': 'Data not loaded'}), 500
    
    # Get latest data for each student
    latest_data = df.sort_values('week').groupby('student_id').last().reset_index()
    
    students = []
    for _, row in latest_data.iterrows():
        students.append({
            'student_id': row['student_id'],
            'avg_performance_score': round(row['avg_performance_score'], 2),
            'attendance_percentage': round(row['attendance_percentage'], 2),
            'daily_study_hours': round(row['daily_study_hours'], 2),
            'risk_level': row['risk_level'],
            'engagement_score': round(row['engagement_score'], 2)
        })
    
    return jsonify(students)

@app.route('/api/student/<student_id>', methods=['GET'])
def get_student_details(student_id):
    """Get detailed data for a specific student"""
    if df is None:
        return jsonify({'error': 'Data not loaded'}), 500
    
    student_data = df[df['student_id'] == student_id]
    
    if student_data.empty:
        return jsonify({'error': 'Student not found'}), 404
    
    # Get historical data
    history = student_data.sort_values('week').to_dict('records')
    
    # Round values
    for record in history:
        for key in record:
            if isinstance(record[key], (float, np.floating)):
                record[key] = round(record[key], 2)
            elif isinstance(record[key], pd.Timestamp):
                record[key] = record[key].isoformat()
    
    # Get latest metrics
    latest = student_data.sort_values('week').iloc[-1]
    
    summary = {
        'student_id': student_id,
        'current_performance': round(latest['avg_performance_score'], 2),
        'current_risk': latest['risk_level'],
        'attendance': round(latest['attendance_percentage'], 2),
        'study_hours': round(latest['daily_study_hours'], 2),
        'trend_slope': round(latest['performance_trend_slope'], 2),
        'history': history
    }
    
    return jsonify(summary)

@app.route('/api/subjects', methods=['GET'])
def get_subjects():
    """Get subject-wise performance"""
    if df is None:
        return jsonify({'error': 'Data not loaded'}), 500
    
    subject_stats = df.groupby('subject').agg({
        'avg_performance_score': 'mean',
        'daily_study_hours': 'mean',
        'attendance_percentage': 'mean',
        'student_id': 'nunique'
    }).reset_index()
    
    subject_stats.columns = ['subject', 'avg_score', 'avg_study_hours', 
                            'avg_attendance', 'student_count']
    
    subjects = subject_stats.to_dict('records')
    
    # Round values
    for subject in subjects:
        for key in subject:
            if isinstance(subject[key], (float, np.floating)):
                subject[key] = round(subject[key], 2)
    
    return jsonify(subjects)

@app.route('/api/predict/performance', methods=['POST'])
def predict_performance():
    """Predict future performance score"""
    if performance_model is None:
        return jsonify({'error': 'Model not loaded'}), 500
    
    try:
        data = request.json
        
        # Extract features in the correct order
        features = []
        for feature_name in performance_model['feature_names']:
            if feature_name not in data:
                return jsonify({'error': f'Missing feature: {feature_name}'}), 400
            features.append(data[feature_name])
        
        # Make prediction
        X = np.array([features])
        X_scaled = performance_model['scaler'].transform(X)
        prediction = performance_model['model'].predict(X_scaled)[0]
        
        return jsonify({
            'predicted_score': round(float(prediction), 2),
            'confidence': 'high' if prediction > 75 else 'medium' if prediction > 60 else 'low'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/predict/risk', methods=['POST'])
def predict_risk():
    """Predict risk level"""
    if risk_model is None:
        return jsonify({'error': 'Model not loaded'}), 500
    
    try:
        data = request.json
        
        # Extract features in the correct order
        features = []
        for feature_name in risk_model['feature_names']:
            if feature_name not in data:
                return jsonify({'error': f'Missing feature: {feature_name}'}), 400
            features.append(data[feature_name])
        
        # Make prediction
        X = np.array([features])
        X_scaled = risk_model['scaler'].transform(X)
        
        prediction = risk_model['model'].predict(X_scaled)[0]
        probabilities = risk_model['model'].predict_proba(X_scaled)[0]
        
        # Get class labels
        classes = risk_model['model'].classes_
        prob_dict = {cls: round(float(prob), 3) for cls, prob in zip(classes, probabilities)}
        
        return jsonify({
            'predicted_risk': prediction,
            'probabilities': prob_dict
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/feature-importance', methods=['GET'])
def get_feature_importance():
    """Get feature importance for both models"""
    if performance_model is None or risk_model is None:
        return jsonify({'error': 'Models not loaded'}), 500
    
    return jsonify({
        'performance_prediction': performance_model['feature_importance'].to_dict('records') if performance_model['feature_importance'] is not None else [],
        'risk_classification': risk_model['feature_importance'].to_dict('records')
    })

@app.route('/api/analytics/risk-distribution', methods=['GET'])
def get_risk_distribution():
    """Get risk level distribution"""
    if df is None:
        return jsonify({'error': 'Data not loaded'}), 500
    
    risk_dist = df.groupby('risk_level').agg({
        'student_id': 'nunique',
        'avg_performance_score': 'mean',
        'attendance_percentage': 'mean',
        'daily_study_hours': 'mean'
    }).reset_index()
    
    risk_dist.columns = ['risk_level', 'student_count', 'avg_score', 
                        'avg_attendance', 'avg_study_hours']
    
    distribution = risk_dist.to_dict('records')
    
    # Round values
    for item in distribution:
        for key in item:
            if isinstance(item[key], (float, np.floating)):
                item[key] = round(item[key], 2)
    
    return jsonify(distribution)

@app.route('/api/analytics/correlations', methods=['GET'])
def get_correlations():
    """Get correlation analysis"""
    if df is None:
        return jsonify({'error': 'Data not loaded'}), 500
    
    # Calculate correlations with performance
    correlation_vars = [
        'attendance_percentage',
        'daily_study_hours',
        'assignment_completion_rate',
        'engagement_score',
        'study_consistency'
    ]
    
    correlations = {}
    for var in correlation_vars:
        corr = df[[var, 'avg_performance_score']].corr().iloc[0, 1]
        correlations[var] = round(float(corr), 3)
    
    return jsonify(correlations)

if __name__ == '__main__':
    print("\n" + "="*60)
    print("STUDENT PERFORMANCE ANALYTICS API")
    print("="*60 + "\n")
    
    # Load data and models
    if load_data_and_models():
        print("\n✓ API ready to start")
        print("\nStarting Flask server on http://localhost:5000")
        print("="*60 + "\n")
        app.run(debug=True, port=5000)
    else:
        print("\n✗ Failed to load data and models")
        print("Please run the data generation and model training scripts first:")
        print("  1. python data_generator.py")
        print("  2. python data_preprocessing.py")
        print("  3. python ml_models.py")
