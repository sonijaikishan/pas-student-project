import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

def process_student_data(df):
    """
    Process the student data DataFrame and return calculated data and statistics.
    """
    # -------------------------------
    # 2️⃣ Automatically detect subjects
    # -------------------------------
    subject_cols = [col for col in df.columns if col not in ['Student', 'Attendance (%)']]

    # -------------------------------
    # 3️⃣ Calculate total and percentage
    # -------------------------------
    df['Total Marks'] = df[subject_cols].sum(axis=1)
    df['Percentage'] = df[subject_cols].mean(axis=1)

    # -------------------------------
    # 4️⃣ Statistical Calculations
    # -------------------------------
    mean_percentage = df['Percentage'].mean()
    var_percentage = df['Percentage'].var()

    mean_attendance = df['Attendance (%)'].mean()
    var_attendance = df['Attendance (%)'].var()

    # -------------------------------
    # 5️⃣ Correlation Analysis
    # -------------------------------
    correlation = df['Attendance (%)'].corr(df['Percentage'])

    # -------------------------------
    # 7️⃣ Predict Trend using Linear Regression
    # -------------------------------
    X = df[['Attendance (%)']].values
    y = df['Percentage'].values

    model = LinearRegression()
    model.fit(X, y)

    predicted = model.predict([[85]])  # Example: Predict for 85% attendance

    # -------------------------------
    # Additional data for visualizations
    # -------------------------------
    pass_count = (df['Percentage'] >= 50).sum()
    fail_count = len(df) - pass_count

    stats = {
        'mean_percentage': round(mean_percentage, 2),
        'var_percentage': round(var_percentage, 2),
        'mean_attendance': round(mean_attendance, 2),
        'var_attendance': round(var_attendance, 2),
        'correlation': round(correlation, 2),
        'predicted_85': round(predicted[0], 2)
    }

    return df, stats, model, subject_cols
