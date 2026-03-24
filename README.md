# Student Performance Predictor

This project implements a simple student performance prediction model using Python. It demonstrates end-to-end data processing without complex machine learning libraries, relying entirely on logical conditions and rule-based predictions.

## Features
- **Synthetic Data Generation**: Creates a mock dataset of students with features like Study Hours, Attendance Percentage, and Previous Scores.
- **Data Cleaning**: Automatically handles missing values by imputing the median, demonstrating basic data prep.
- **Data Visualization**: Generates analytical plots using matplotlib and seaborn. Outputs include:
  - Feature Correlation Heatmap
  - Distributions of Scores
  - Scatter plots of study habits
- **Logical Rules Prediction**: Applies straightforward conditional rules (IF-THEN statements) to predict whether a student will Pass or Fail based on their attributes, rather than using an opaque machine learning model.

## Requirements
Ensure you have the following Python packages installed:
```bash
pip install pandas numpy matplotlib seaborn
```

## Usage

### 1. Web Interface (No Installation Required)
Simply double-click the `index.html` file in this folder to open the beautiful glassmorphism web interface in your browser. You can enter your metrics interactively to determine if you will pass or fail based on the rules.

### 2. Python Script Data Generation
Run the script to generate data, apply predictions, and output statistical visualizations:
```bash
python student_performance.py
```

### Outputs
- `student_performance_results.csv`: Contains the generated dataset along with the logic-based predictions and the "actual" pass/fail targets.
- `correlation_heatmap.png`: Matrix showing relationships between features.
- `distribution_scores.png`: Histogram displaying score distributions.
- `scatter_hours_attendance.png`: Scatter plot mapping study habits against class attendance.
