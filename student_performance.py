import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

def generate_data(num_students=200):
    np.random.seed(42)
    # Features
    study_hours = np.random.uniform(1, 10, num_students)
    attendance = np.random.uniform(50, 100, num_students)
    prev_scores = np.random.uniform(40, 100, num_students)
    
    # Introduce some missing values randomly
    # 5% missing in study_hours
    missing_indices = np.random.choice(num_students, int(0.05 * num_students), replace=False)
    study_hours[missing_indices] = np.nan
    
    # Create DataFrame
    df = pd.DataFrame({
        'Study_Hours': study_hours,
        'Attendance_Percent': attendance,
        'Previous_Score': prev_scores
    })
    
    # Actual Target based on some hidden logic + noise
    # Pass if (hours > 4 AND attendance > 75 AND prev > 60) OR (hours > 7 AND attendance > 65)
    pass_condition_1 = (df['Study_Hours'] > 4) & (df['Attendance_Percent'] > 75) & (df['Previous_Score'] > 60)
    pass_condition_2 = (df['Study_Hours'] > 7) & (df['Attendance_Percent'] > 65)
    
    df['Actual_Pass'] = (pass_condition_1 | pass_condition_2).astype(int)
    
    # Add some noise to make it realistic (flip 5% of labels)
    flip_indices = np.random.choice(num_students, int(0.05 * num_students), replace=False)
    df.loc[flip_indices, 'Actual_Pass'] = 1 - df.loc[flip_indices, 'Actual_Pass']
    
    return df

def clean_data(df):
    print("--- Data Cleaning ---")
    print(f"Initial missing values:\n{df.isnull().sum()}\n")
    
    # Strategy: Fill missing Study_Hours with median
    median_hours = df['Study_Hours'].median()
    df.fillna({'Study_Hours': median_hours}, inplace=True)
    
    print(f"Missing values after cleaning:\n{df.isnull().sum()}\n")
    return df

def visualize_data(df):
    print("--- Generating Visualizations ---")
    sns.set_theme(style="whitegrid")
    
    # 1. Distribution of Scores
    plt.figure(figsize=(8, 5))
    sns.histplot(data=df, x='Previous_Score', hue='Actual_Pass', kde=True, bins=20, palette='Set2')
    plt.title('Distribution of Previous Scores by Pass/Fail')
    plt.savefig('distribution_scores.png')
    plt.close()
    
    # 2. Scatter plot: Study Hours vs Attendance
    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=df, x='Study_Hours', y='Attendance_Percent', hue='Actual_Pass', palette='Set1', alpha=0.7)
    plt.title('Study Hours vs Attendance')
    plt.savefig('scatter_hours_attendance.png')
    plt.close()
    
    # 3. Correlation Heatmap
    plt.figure(figsize=(6, 5))
    
    # Select numeric columns only for correlation
    numeric_df = df.select_dtypes(include=[np.number])
    
    sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Feature Correlation Heatmap')
    plt.savefig('correlation_heatmap.png')
    plt.close()
    
    print("Visualizations saved as PNG files: 'distribution_scores.png', 'scatter_hours_attendance.png', 'correlation_heatmap.png'\n")

def predict_performance(df):
    print("--- Applying Logical Conditions for Prediction ---")
    # Simple explicit logic applied to each student
    # Condition: If study hours >= 5 AND Attendance >= 70% -> Predict Pass (1), else Fail (0)
    
    predictions = []
    for _, row in df.iterrows():
        # Applying a rule-based logic to predict passing
        if row['Study_Hours'] >= 5 and row['Attendance_Percent'] >= 70 and row['Previous_Score'] >= 50:
            predictions.append(1)
        elif row['Previous_Score'] >= 80 and row['Attendance_Percent'] >= 60:
            predictions.append(1)
        elif row['Study_Hours'] >= 8 and row['Attendance_Percent'] >= 65:
            predictions.append(1)
        else:
            predictions.append(0)
            
    df['Predicted_Pass'] = predictions
    
    # Evaluate
    correct = (df['Actual_Pass'] == df['Predicted_Pass']).sum()
    total = len(df)
    accuracy = correct / total
    
    print(f"Rule-Based Prediction Accuracy: {accuracy * 100:.2f}%\n")
    
    # Show sample predictions
    print("Sample Predictions vs Actual:")
    print(df[['Study_Hours', 'Attendance_Percent', 'Previous_Score', 'Predicted_Pass', 'Actual_Pass']].head(10))
    
    return df

def main():
    print("========== Student Performance Predictor ==========\n")
    
    # 1. Generate Data
    df_raw = generate_data(num_students=300)
    print("Synthetic data generated with 300 records.")
    
    # 2. Data Cleaning
    df_clean = clean_data(df_raw.copy())
    
    # 3. Visualization
    visualize_data(df_clean)
    
    # 4. Prediction
    df_final = predict_performance(df_clean)
    
    # Save the final dataset
    df_final.to_csv('student_performance_results.csv', index=False)
    print("\nFinal dataset saved to 'student_performance_results.csv'")
    print("\n========== Process Completed ==========")

if __name__ == "__main__":
    main()
