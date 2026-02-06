"""
Data preprocessing and feature engineering pipeline
"""
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
import warnings
warnings.filterwarnings('ignore')

class DataPreprocessor:
    """
    Handles data cleaning, preprocessing, and feature engineering
    """
    
    def __init__(self):
        self.scaler = StandardScaler()
        self.imputer = SimpleImputer(strategy='mean')
        
    def load_data(self, filepath):
        """Load data from CSV file"""
        df = pd.read_csv(filepath)
        print(f"✓ Loaded {len(df)} records")
        return df
    
    def clean_data(self, df):
        """
        Clean the dataset:
        - Handle missing values
        - Remove duplicates
        - Fix data types
        """
        df_clean = df.copy()
        
        # Convert date to datetime
        df_clean['date'] = pd.to_datetime(df_clean['date'])
        
        # Remove duplicates
        initial_count = len(df_clean)
        df_clean = df_clean.drop_duplicates()
        if len(df_clean) < initial_count:
            print(f"✓ Removed {initial_count - len(df_clean)} duplicate records")
        
        # Handle missing values
        numeric_columns = ['daily_study_hours', 'quiz_score', 'exam_score', 
                          'attendance_percentage', 'assignment_completion_rate']
        
        missing_before = df_clean[numeric_columns].isnull().sum().sum()
        
        # Impute missing values with mean
        for col in numeric_columns:
            if df_clean[col].isnull().any():
                df_clean[col].fillna(df_clean[col].mean(), inplace=True)
        
        missing_after = df_clean[numeric_columns].isnull().sum().sum()
        if missing_before > 0:
            print(f"✓ Imputed {missing_before} missing values")
        
        # Fill missing goals_achieved with 0
        df_clean['goals_achieved'].fillna(0, inplace=True)
        
        return df_clean
    
    def engineer_features(self, df):
        """
        Create derived features for ML models
        """
        df_features = df.copy()
        
        # 1. Study Consistency Index
        # Measure how consistent study hours are (lower std = more consistent)
        student_study_stats = df_features.groupby('student_id')['daily_study_hours'].agg(['mean', 'std'])
        student_study_stats['study_consistency'] = 1 / (1 + student_study_stats['std'])
        df_features = df_features.merge(
            student_study_stats[['study_consistency']], 
            left_on='student_id', 
            right_index=True
        )
        
        # 2. Performance Trend Slope
        # Calculate the slope of performance over time for each student
        def calculate_trend(group):
            if len(group) < 2:
                return 0
            x = np.arange(len(group))
            y = group['exam_score'].values
            if len(x) > 1:
                slope = np.polyfit(x, y, 1)[0]
                return slope
            return 0
        
        trends = df_features.groupby('student_id').apply(calculate_trend)
        trends_df = pd.DataFrame({'performance_trend_slope': trends})
        df_features = df_features.merge(
            trends_df, 
            left_on='student_id', 
            right_index=True
        )
        
        # 3. Overall Completion Rate
        df_features['goal_completion_rate'] = (
            df_features['goals_achieved'] / df_features['goals_set'].replace(0, 1)
        ) * 100
        
        # 4. Average Performance Score
        df_features['avg_performance_score'] = (
            df_features['quiz_score'] * 0.4 + 
            df_features['exam_score'] * 0.6
        )
        
        # 5. Engagement Score (composite metric)
        df_features['engagement_score'] = (
            df_features['attendance_percentage'] * 0.3 +
            df_features['assignment_completion_rate'] * 0.3 +
            (df_features['days_active'] / 7 * 100) * 0.4
        )
        
        # 6. Study Efficiency (performance per study hour)
        df_features['study_efficiency'] = (
            df_features['avg_performance_score'] / 
            df_features['daily_study_hours'].replace(0, 1)
        )
        
        # 7. Cumulative metrics
        df_features = df_features.sort_values(['student_id', 'week'])
        df_features['cumulative_avg_score'] = df_features.groupby('student_id')['avg_performance_score'].expanding().mean().reset_index(0, drop=True)
        
        # 8. Week-over-week change
        df_features['score_change'] = df_features.groupby('student_id')['avg_performance_score'].diff().fillna(0)
        
        print(f"✓ Engineered {8} new features")
        
        return df_features
    
    def create_risk_labels(self, df):
        """
        Create risk classification labels based on performance metrics
        
        Risk Levels:
        - Low Risk: High performance, good attendance, consistent study
        - Medium Risk: Average performance with some concerning metrics
        - High Risk: Low performance, poor attendance, or inconsistent study
        """
        df_labeled = df.copy()
        
        def assign_risk(row):
            risk_score = 0
            
            # Performance factors
            if row['avg_performance_score'] < 60:
                risk_score += 3
            elif row['avg_performance_score'] < 75:
                risk_score += 1
            
            # Attendance factor
            if row['attendance_percentage'] < 70:
                risk_score += 2
            elif row['attendance_percentage'] < 85:
                risk_score += 1
            
            # Study hours factor
            if row['daily_study_hours'] < 2:
                risk_score += 2
            elif row['daily_study_hours'] < 3:
                risk_score += 1
            
            # Completion rate factor
            if row['assignment_completion_rate'] < 60:
                risk_score += 2
            elif row['assignment_completion_rate'] < 80:
                risk_score += 1
            
            # Trend factor
            if row['performance_trend_slope'] < -2:
                risk_score += 2
            elif row['performance_trend_slope'] < 0:
                risk_score += 1
            
            # Classify based on total risk score
            if risk_score >= 6:
                return 'high'
            elif risk_score >= 3:
                return 'medium'
            else:
                return 'low'
        
        df_labeled['risk_level'] = df_labeled.apply(assign_risk, axis=1)
        
        # Create numeric risk score for regression
        risk_mapping = {'low': 0, 'medium': 1, 'high': 2}
        df_labeled['risk_score'] = df_labeled['risk_level'].map(risk_mapping)
        
        print(f"✓ Created risk labels")
        print(f"  - Low Risk: {(df_labeled['risk_level'] == 'low').sum()}")
        print(f"  - Medium Risk: {(df_labeled['risk_level'] == 'medium').sum()}")
        print(f"  - High Risk: {(df_labeled['risk_level'] == 'high').sum()}")
        
        return df_labeled
    
    def prepare_ml_features(self, df):
        """
        Prepare feature matrix for ML models
        """
        feature_columns = [
            'attendance_percentage',
            'daily_study_hours',
            'assignment_completion_rate',
            'quiz_score',
            'goals_set',
            'goals_achieved',
            'days_active',
            'study_consistency',
            'performance_trend_slope',
            'goal_completion_rate',
            'engagement_score',
            'study_efficiency',
            'week'
        ]
        
        X = df[feature_columns].copy()
        
        # Handle any remaining NaN values
        X = X.fillna(X.mean())
        
        return X, feature_columns
    
    def get_processed_data(self, filepath):
        """
        Complete preprocessing pipeline
        """
        print("\n=== Data Preprocessing Pipeline ===\n")
        
        # Load data
        df = self.load_data(filepath)
        
        # Clean data
        df = self.clean_data(df)
        
        # Engineer features
        df = self.engineer_features(df)
        
        # Create risk labels
        df = self.create_risk_labels(df)
        
        print("\n✓ Preprocessing complete!")
        
        return df

if __name__ == "__main__":
    preprocessor = DataPreprocessor()
    df = preprocessor.get_processed_data("student_performance_data.csv")
    
    # Save processed data
    df.to_csv("processed_student_data.csv", index=False)
    print(f"\n✓ Saved processed data to processed_student_data.csv")
    
    print(f"\nProcessed Data Shape: {df.shape}")
    print(f"\nNew Features:")
    new_features = ['study_consistency', 'performance_trend_slope', 'goal_completion_rate',
                   'avg_performance_score', 'engagement_score', 'study_efficiency', 'risk_level']
    print(df[new_features].head(10))
