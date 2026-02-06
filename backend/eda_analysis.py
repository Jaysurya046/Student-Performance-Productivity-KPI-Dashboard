"""
Exploratory Data Analysis (EDA) module
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

class EDAAnalyzer:
    """
    Perform exploratory data analysis and generate insights
    """
    
    def __init__(self, df):
        self.df = df
        self.insights = []
        
    def generate_summary_statistics(self):
        """Generate comprehensive summary statistics"""
        print("\n=== Summary Statistics ===\n")
        
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        summary = self.df[numeric_cols].describe()
        
        print(summary)
        
        return summary
    
    def analyze_correlations(self):
        """
        Analyze correlations between study behavior and performance
        """
        print("\n=== Correlation Analysis ===\n")
        
        # Key variables for correlation
        correlation_vars = [
            'attendance_percentage',
            'daily_study_hours',
            'assignment_completion_rate',
            'quiz_score',
            'exam_score',
            'avg_performance_score',
            'study_consistency',
            'engagement_score',
            'performance_trend_slope'
        ]
        
        # Calculate correlation matrix
        corr_matrix = self.df[correlation_vars].corr()
        
        # Focus on correlations with performance
        performance_corr = corr_matrix['avg_performance_score'].sort_values(ascending=False)
        
        print("Correlation with Average Performance Score:")
        print(performance_corr)
        
        # Generate insights
        self.insights.append({
            'type': 'correlation',
            'title': 'Key Performance Drivers',
            'data': performance_corr.to_dict()
        })
        
        # Save correlation heatmap
        plt.figure(figsize=(12, 10))
        sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0, 
                   fmt='.2f', square=True, linewidths=1)
        plt.title('Correlation Matrix: Study Behavior vs Performance', fontsize=16, fontweight='bold')
        plt.tight_layout()
        plt.savefig('eda_correlation_heatmap.png', dpi=300, bbox_inches='tight')
        print("\n✓ Saved correlation heatmap to eda_correlation_heatmap.png")
        plt.close()
        
        return corr_matrix
    
    def analyze_distributions(self):
        """Analyze distributions of key metrics"""
        print("\n=== Distribution Analysis ===\n")
        
        key_metrics = [
            'avg_performance_score',
            'daily_study_hours',
            'attendance_percentage',
            'engagement_score'
        ]
        
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        axes = axes.ravel()
        
        for idx, metric in enumerate(key_metrics):
            axes[idx].hist(self.df[metric].dropna(), bins=30, edgecolor='black', alpha=0.7)
            axes[idx].set_title(f'Distribution of {metric.replace("_", " ").title()}', 
                              fontweight='bold')
            axes[idx].set_xlabel(metric.replace("_", " ").title())
            axes[idx].set_ylabel('Frequency')
            
            # Add mean line
            mean_val = self.df[metric].mean()
            axes[idx].axvline(mean_val, color='red', linestyle='--', 
                            label=f'Mean: {mean_val:.2f}')
            axes[idx].legend()
        
        plt.tight_layout()
        plt.savefig('eda_distributions.png', dpi=300, bbox_inches='tight')
        print("✓ Saved distribution plots to eda_distributions.png")
        plt.close()
    
    def analyze_risk_groups(self):
        """Analyze characteristics of different risk groups"""
        print("\n=== Risk Group Analysis ===\n")
        
        risk_summary = self.df.groupby('risk_level').agg({
            'avg_performance_score': 'mean',
            'attendance_percentage': 'mean',
            'daily_study_hours': 'mean',
            'assignment_completion_rate': 'mean',
            'engagement_score': 'mean',
            'student_id': 'nunique'
        }).round(2)
        
        risk_summary.columns = ['Avg Score', 'Attendance %', 'Study Hours', 
                               'Completion %', 'Engagement', 'Student Count']
        
        print(risk_summary)
        
        # Visualize risk groups
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        
        # Risk distribution
        risk_counts = self.df['risk_level'].value_counts()
        axes[0].bar(risk_counts.index, risk_counts.values, 
                   color=['green', 'orange', 'red'])
        axes[0].set_title('Student Risk Distribution', fontweight='bold', fontsize=14)
        axes[0].set_xlabel('Risk Level')
        axes[0].set_ylabel('Number of Records')
        
        # Performance by risk
        self.df.boxplot(column='avg_performance_score', by='risk_level', ax=axes[1])
        axes[1].set_title('Performance Score by Risk Level', fontweight='bold', fontsize=14)
        axes[1].set_xlabel('Risk Level')
        axes[1].set_ylabel('Average Performance Score')
        plt.suptitle('')
        
        plt.tight_layout()
        plt.savefig('eda_risk_analysis.png', dpi=300, bbox_inches='tight')
        print("\n✓ Saved risk analysis to eda_risk_analysis.png")
        plt.close()
        
        return risk_summary
    
    def analyze_temporal_trends(self):
        """Analyze trends over time"""
        print("\n=== Temporal Trend Analysis ===\n")
        
        # Weekly aggregates
        weekly_trends = self.df.groupby('week').agg({
            'avg_performance_score': 'mean',
            'daily_study_hours': 'mean',
            'attendance_percentage': 'mean',
            'engagement_score': 'mean'
        }).round(2)
        
        # Plot trends
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        
        metrics = [
            ('avg_performance_score', 'Average Performance Score'),
            ('daily_study_hours', 'Daily Study Hours'),
            ('attendance_percentage', 'Attendance Percentage'),
            ('engagement_score', 'Engagement Score')
        ]
        
        for idx, (metric, title) in enumerate(metrics):
            ax = axes[idx // 2, idx % 2]
            ax.plot(weekly_trends.index, weekly_trends[metric], 
                   marker='o', linewidth=2, markersize=6)
            ax.set_title(f'{title} Over Time', fontweight='bold')
            ax.set_xlabel('Week')
            ax.set_ylabel(title)
            ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('eda_temporal_trends.png', dpi=300, bbox_inches='tight')
        print("✓ Saved temporal trends to eda_temporal_trends.png")
        plt.close()
        
        return weekly_trends
    
    def analyze_subject_performance(self):
        """Analyze performance across subjects"""
        print("\n=== Subject-wise Performance Analysis ===\n")
        
        subject_stats = self.df.groupby('subject').agg({
            'avg_performance_score': ['mean', 'std'],
            'daily_study_hours': 'mean',
            'attendance_percentage': 'mean'
        }).round(2)
        
        print(subject_stats)
        
        # Visualize
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        
        # Performance by subject
        subject_perf = self.df.groupby('subject')['avg_performance_score'].mean().sort_values()
        axes[0].barh(subject_perf.index, subject_perf.values, color='skyblue')
        axes[0].set_title('Average Performance by Subject', fontweight='bold', fontsize=14)
        axes[0].set_xlabel('Average Performance Score')
        
        # Study hours by subject
        subject_hours = self.df.groupby('subject')['daily_study_hours'].mean().sort_values()
        axes[1].barh(subject_hours.index, subject_hours.values, color='lightcoral')
        axes[1].set_title('Average Study Hours by Subject', fontweight='bold', fontsize=14)
        axes[1].set_xlabel('Daily Study Hours')
        
        plt.tight_layout()
        plt.savefig('eda_subject_analysis.png', dpi=300, bbox_inches='tight')
        print("\n✓ Saved subject analysis to eda_subject_analysis.png")
        plt.close()
        
        return subject_stats
    
    def generate_insights_report(self):
        """Generate a comprehensive insights report"""
        print("\n=== Generating Insights Report ===\n")
        
        insights = []
        
        # Overall statistics
        insights.append({
            'category': 'Overall Statistics',
            'metrics': {
                'total_students': self.df['student_id'].nunique(),
                'total_records': len(self.df),
                'avg_performance': round(self.df['avg_performance_score'].mean(), 2),
                'avg_study_hours': round(self.df['daily_study_hours'].mean(), 2),
                'avg_attendance': round(self.df['attendance_percentage'].mean(), 2)
            }
        })
        
        # Risk distribution
        risk_dist = self.df['risk_level'].value_counts().to_dict()
        insights.append({
            'category': 'Risk Distribution',
            'metrics': risk_dist
        })
        
        # Top correlations
        corr_with_performance = self.df[[
            'attendance_percentage', 'daily_study_hours', 
            'assignment_completion_rate', 'avg_performance_score'
        ]].corr()['avg_performance_score'].drop('avg_performance_score').to_dict()
        
        insights.append({
            'category': 'Performance Drivers',
            'metrics': corr_with_performance
        })
        
        # Subject performance
        subject_perf = self.df.groupby('subject')['avg_performance_score'].mean().to_dict()
        insights.append({
            'category': 'Subject Performance',
            'metrics': subject_perf
        })
        
        return insights
    
    def run_complete_eda(self):
        """Run complete EDA pipeline"""
        print("\n" + "="*50)
        print("EXPLORATORY DATA ANALYSIS")
        print("="*50)
        
        # Summary statistics
        self.generate_summary_statistics()
        
        # Correlation analysis
        self.analyze_correlations()
        
        # Distribution analysis
        self.analyze_distributions()
        
        # Risk group analysis
        self.analyze_risk_groups()
        
        # Temporal trends
        self.analyze_temporal_trends()
        
        # Subject analysis
        self.analyze_subject_performance()
        
        # Generate insights
        insights = self.generate_insights_report()
        
        print("\n" + "="*50)
        print("EDA COMPLETE")
        print("="*50)
        
        return insights

if __name__ == "__main__":
    # Load processed data
    df = pd.read_csv("processed_student_data.csv")
    
    # Run EDA
    eda = EDAAnalyzer(df)
    insights = eda.run_complete_eda()
    
    print("\n✓ All EDA visualizations saved!")
    print("  - eda_correlation_heatmap.png")
    print("  - eda_distributions.png")
    print("  - eda_risk_analysis.png")
    print("  - eda_temporal_trends.png")
    print("  - eda_subject_analysis.png")
