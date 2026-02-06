"""
Generate realistic synthetic student performance data for the dashboard
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

def generate_student_data(num_students=100, num_weeks=12):
    """
    Generate synthetic student performance data
    
    Parameters:
    - num_students: Number of students to generate data for
    - num_weeks: Number of weeks of historical data
    
    Returns:
    - DataFrame with student performance data
    """
    
    students = []
    student_ids = [f"STU{str(i).zfill(4)}" for i in range(1, num_students + 1)]
    subjects = ['Mathematics', 'Science', 'English', 'History', 'Computer Science']
    
    # Define student archetypes for realistic variation
    archetypes = {
        'high_performer': {'base_score': 85, 'study_hours': 5, 'attendance': 95, 'consistency': 0.9},
        'average_student': {'base_score': 70, 'study_hours': 3, 'attendance': 80, 'consistency': 0.7},
        'struggling': {'base_score': 55, 'study_hours': 2, 'attendance': 65, 'consistency': 0.5},
        'inconsistent': {'base_score': 65, 'study_hours': 3.5, 'attendance': 75, 'consistency': 0.4},
    }
    
    start_date = datetime.now() - timedelta(weeks=num_weeks)
    
    for student_id in student_ids:
        # Assign archetype
        archetype_name = random.choices(
            list(archetypes.keys()),
            weights=[0.25, 0.40, 0.20, 0.15],
            k=1
        )[0]
        archetype = archetypes[archetype_name]
        
        # Generate weekly data
        for week in range(num_weeks):
            current_date = start_date + timedelta(weeks=week)
            
            for subject in subjects:
                # Add subject-specific variation
                subject_modifier = random.uniform(-5, 5)
                
                # Calculate metrics with some randomness
                base_score = archetype['base_score'] + subject_modifier
                
                # Study hours with weekly variation
                study_hours = max(0, archetype['study_hours'] + 
                                np.random.normal(0, 1 - archetype['consistency']))
                
                # Attendance (0-100%)
                attendance = min(100, max(0, archetype['attendance'] + 
                                        np.random.normal(0, 10)))
                
                # Assignment completion (0-100%)
                completion_rate = min(100, max(0, 
                    archetype['base_score'] + np.random.normal(0, 15)))
                
                # Quiz score (influenced by study hours and attendance)
                quiz_score = min(100, max(0, 
                    base_score + 
                    (study_hours * 2) + 
                    (attendance * 0.1) + 
                    np.random.normal(0, 10)))
                
                # Exam score (similar but with more weight on study hours)
                exam_score = min(100, max(0, 
                    base_score + 
                    (study_hours * 3) + 
                    (attendance * 0.15) + 
                    np.random.normal(0, 12)))
                
                # Goals set and achieved
                goals_set = random.randint(2, 5)
                goals_achieved = min(goals_set, 
                    int(goals_set * (archetype['consistency'] + random.uniform(-0.2, 0.2))))
                
                # Days active in week
                days_active = min(7, max(0, int(study_hours * 1.5 + random.uniform(-1, 1))))
                
                students.append({
                    'student_id': student_id,
                    'week': week + 1,
                    'date': current_date.strftime('%Y-%m-%d'),
                    'subject': subject,
                    'archetype': archetype_name,
                    'attendance_percentage': round(attendance, 2),
                    'daily_study_hours': round(study_hours, 2),
                    'assignment_completion_rate': round(completion_rate, 2),
                    'quiz_score': round(quiz_score, 2),
                    'exam_score': round(exam_score, 2),
                    'goals_set': goals_set,
                    'goals_achieved': goals_achieved,
                    'days_active': days_active,
                })
    
    df = pd.DataFrame(students)
    return df

def add_missing_values(df, missing_rate=0.05):
    """
    Introduce realistic missing values to simulate real-world data
    """
    df_copy = df.copy()
    
    # Columns that can have missing values
    nullable_columns = ['daily_study_hours', 'quiz_score', 'exam_score', 'goals_achieved']
    
    for col in nullable_columns:
        mask = np.random.random(len(df_copy)) < missing_rate
        df_copy.loc[mask, col] = np.nan
    
    return df_copy

if __name__ == "__main__":
    print("Generating student performance data...")
    
    # Generate data
    df = generate_student_data(num_students=100, num_weeks=12)
    
    # Add some missing values
    df = add_missing_values(df, missing_rate=0.05)
    
    # Save to CSV
    output_file = "student_performance_data.csv"
    df.to_csv(output_file, index=False)
    
    print(f"✓ Generated {len(df)} records for {df['student_id'].nunique()} students")
    print(f"✓ Data saved to {output_file}")
    print(f"\nData Summary:")
    print(f"  - Students: {df['student_id'].nunique()}")
    print(f"  - Weeks: {df['week'].nunique()}")
    print(f"  - Subjects: {df['subject'].nunique()}")
    print(f"  - Total Records: {len(df)}")
    print(f"\nSample Statistics:")
    print(df[['attendance_percentage', 'daily_study_hours', 'quiz_score', 'exam_score']].describe())
