"""
Machine Learning Models for Student Performance Prediction
"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import (
    mean_squared_error, r2_score, mean_absolute_error,
    classification_report, confusion_matrix, accuracy_score,
    precision_recall_fscore_support
)
from sklearn.preprocessing import StandardScaler
import joblib
import warnings
warnings.filterwarnings('ignore')

class PerformancePredictionModel:
    """
    Regression model to predict future academic performance scores
    """
    
    def __init__(self):
        self.model = None
        self.scaler = StandardScaler()
        self.feature_names = None
        self.feature_importance = None
        
    def prepare_data(self, df):
        """Prepare features and target for regression"""
        
        # Features for prediction
        feature_columns = [
            'attendance_percentage',
            'daily_study_hours',
            'assignment_completion_rate',
            'quiz_score',
            'goals_achieved',
            'days_active',
            'study_consistency',
            'engagement_score',
            'study_efficiency',
            'week'
        ]
        
        X = df[feature_columns].copy()
        y = df['exam_score'].copy()  # Predicting future exam scores
        
        # Handle any NaN values
        X = X.fillna(X.mean())
        y = y.fillna(y.mean())
        
        self.feature_names = feature_columns
        
        return X, y
    
    def train(self, X, y, test_size=0.2):
        """Train the regression model"""
        print("\n=== Training Performance Prediction Model ===\n")
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=42
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train multiple models and select the best
        models = {
            'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42, max_depth=10),
            'Gradient Boosting': GradientBoostingRegressor(n_estimators=100, random_state=42),
            'Linear Regression': LinearRegression()
        }
        
        best_score = -np.inf
        best_model_name = None
        
        for name, model in models.items():
            model.fit(X_train_scaled, y_train)
            score = model.score(X_test_scaled, y_test)
            print(f"{name} R² Score: {score:.4f}")
            
            if score > best_score:
                best_score = score
                best_model_name = name
                self.model = model
        
        print(f"\n✓ Best Model: {best_model_name} (R² = {best_score:.4f})")
        
        # Evaluate on test set
        y_pred = self.model.predict(X_test_scaled)
        
        mse = mean_squared_error(y_test, y_pred)
        rmse = np.sqrt(mse)
        mae = mean_absolute_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
        print(f"\nModel Evaluation Metrics:")
        print(f"  - RMSE: {rmse:.4f}")
        print(f"  - MAE: {mae:.4f}")
        print(f"  - R² Score: {r2:.4f}")
        
        # Feature importance
        if hasattr(self.model, 'feature_importances_'):
            self.feature_importance = pd.DataFrame({
                'feature': self.feature_names,
                'importance': self.model.feature_importances_
            }).sort_values('importance', ascending=False)
            
            print(f"\nTop 5 Feature Importances:")
            print(self.feature_importance.head())
        
        # Cross-validation
        cv_scores = cross_val_score(self.model, X_train_scaled, y_train, cv=5, 
                                    scoring='r2')
        print(f"\nCross-Validation R² Scores: {cv_scores}")
        print(f"Mean CV R² Score: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")
        
        return {
            'rmse': rmse,
            'mae': mae,
            'r2': r2,
            'cv_scores': cv_scores.tolist(),
            'feature_importance': self.feature_importance.to_dict('records') if self.feature_importance is not None else None
        }
    
    def predict(self, X):
        """Make predictions on new data"""
        X_scaled = self.scaler.transform(X)
        return self.model.predict(X_scaled)
    
    def save_model(self, filepath='performance_prediction_model.pkl'):
        """Save the trained model"""
        joblib.dump({
            'model': self.model,
            'scaler': self.scaler,
            'feature_names': self.feature_names,
            'feature_importance': self.feature_importance
        }, filepath)
        print(f"\n✓ Model saved to {filepath}")
    
    def load_model(self, filepath='performance_prediction_model.pkl'):
        """Load a trained model"""
        data = joblib.load(filepath)
        self.model = data['model']
        self.scaler = data['scaler']
        self.feature_names = data['feature_names']
        self.feature_importance = data['feature_importance']
        print(f"✓ Model loaded from {filepath}")


class RiskClassificationModel:
    """
    Classification model to identify students at risk of underperformance
    """
    
    def __init__(self):
        self.model = None
        self.scaler = StandardScaler()
        self.feature_names = None
        self.feature_importance = None
        
    def prepare_data(self, df):
        """Prepare features and target for classification"""
        
        # Features for classification
        feature_columns = [
            'attendance_percentage',
            'daily_study_hours',
            'assignment_completion_rate',
            'quiz_score',
            'exam_score',
            'goals_achieved',
            'days_active',
            'study_consistency',
            'performance_trend_slope',
            'engagement_score',
            'study_efficiency',
            'week'
        ]
        
        X = df[feature_columns].copy()
        y = df['risk_level'].copy()  # low, medium, high
        
        # Handle any NaN values
        X = X.fillna(X.mean())
        
        self.feature_names = feature_columns
        
        return X, y
    
    def train(self, X, y, test_size=0.2):
        """Train the classification model"""
        print("\n=== Training Risk Classification Model ===\n")
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=42, stratify=y
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train Random Forest Classifier
        self.model = RandomForestClassifier(
            n_estimators=100,
            random_state=42,
            max_depth=10,
            class_weight='balanced'
        )
        
        self.model.fit(X_train_scaled, y_train)
        
        # Evaluate
        y_pred = self.model.predict(X_test_scaled)
        
        accuracy = accuracy_score(y_test, y_pred)
        print(f"Accuracy: {accuracy:.4f}")
        
        print(f"\nClassification Report:")
        print(classification_report(y_test, y_pred))
        
        print(f"\nConfusion Matrix:")
        cm = confusion_matrix(y_test, y_pred, labels=['low', 'medium', 'high'])
        print(cm)
        
        # Feature importance
        self.feature_importance = pd.DataFrame({
            'feature': self.feature_names,
            'importance': self.model.feature_importances_
        }).sort_values('importance', ascending=False)
        
        print(f"\nTop 5 Feature Importances:")
        print(self.feature_importance.head())
        
        # Cross-validation
        cv_scores = cross_val_score(self.model, X_train_scaled, y_train, cv=5, 
                                    scoring='accuracy')
        print(f"\nCross-Validation Accuracy Scores: {cv_scores}")
        print(f"Mean CV Accuracy: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")
        
        # Calculate precision, recall, f1 for each class
        precision, recall, f1, support = precision_recall_fscore_support(
            y_test, y_pred, labels=['low', 'medium', 'high']
        )
        
        return {
            'accuracy': accuracy,
            'precision': precision.tolist(),
            'recall': recall.tolist(),
            'f1_score': f1.tolist(),
            'cv_scores': cv_scores.tolist(),
            'confusion_matrix': cm.tolist(),
            'feature_importance': self.feature_importance.to_dict('records')
        }
    
    def predict(self, X):
        """Make predictions on new data"""
        X_scaled = self.scaler.transform(X)
        return self.model.predict(X_scaled)
    
    def predict_proba(self, X):
        """Get prediction probabilities"""
        X_scaled = self.scaler.transform(X)
        return self.model.predict_proba(X_scaled)
    
    def save_model(self, filepath='risk_classification_model.pkl'):
        """Save the trained model"""
        joblib.dump({
            'model': self.model,
            'scaler': self.scaler,
            'feature_names': self.feature_names,
            'feature_importance': self.feature_importance
        }, filepath)
        print(f"\n✓ Model saved to {filepath}")
    
    def load_model(self, filepath='risk_classification_model.pkl'):
        """Load a trained model"""
        data = joblib.load(filepath)
        self.model = data['model']
        self.scaler = data['scaler']
        self.feature_names = data['feature_names']
        self.feature_importance = data['feature_importance']
        print(f"✓ Model loaded from {filepath}")


def train_all_models(df):
    """Train both models and save them"""
    print("\n" + "="*60)
    print("MACHINE LEARNING MODEL TRAINING")
    print("="*60)
    
    # Train Performance Prediction Model
    perf_model = PerformancePredictionModel()
    X_perf, y_perf = perf_model.prepare_data(df)
    perf_metrics = perf_model.train(X_perf, y_perf)
    perf_model.save_model('performance_prediction_model.pkl')
    
    print("\n" + "-"*60 + "\n")
    
    # Train Risk Classification Model
    risk_model = RiskClassificationModel()
    X_risk, y_risk = risk_model.prepare_data(df)
    risk_metrics = risk_model.train(X_risk, y_risk)
    risk_model.save_model('risk_classification_model.pkl')
    
    print("\n" + "="*60)
    print("MODEL TRAINING COMPLETE")
    print("="*60)
    
    return {
        'performance_prediction': perf_metrics,
        'risk_classification': risk_metrics
    }


if __name__ == "__main__":
    # Load processed data
    df = pd.read_csv("processed_student_data.csv")
    
    # Train all models
    metrics = train_all_models(df)
    
    print("\n✓ All models trained and saved successfully!")
    print("\nModel Files:")
    print("  - performance_prediction_model.pkl")
    print("  - risk_classification_model.pkl")
