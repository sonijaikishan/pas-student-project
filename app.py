from flask import Flask, request, render_template, jsonify
import pandas as pd
import numpy as np
import io
from sklearn.linear_model import LinearRegression
import plotly.graph_objects as go
import plotly.express as px
from student import process_student_data

app = Flask(__name__)

# Sample CSV content for display
SAMPLE_CSV = """Student,Attendance (%),DCCN,PAS,DCLD,DS,Business Essentials
A,92,88,90,85,87,89
B,85,72,78,74,75,77
C,78,65,70,66,67,68
D,95,91,95,90,92,94
E,88,80,85,82,84,83
F,70,60,62,59,60,63
G,60,55,58,50,52,54
H,82,70,75,68,71,72
I,89,84,88,82,85,86
J,76,67,70,65,68,69"""

EXPECTED_COLUMNS = ['Student', 'Attendance (%)', 'DCCN', 'PAS', 'DCLD', 'DS', 'Business Essentials']

def validate_csv(df):
    if list(df.columns) != EXPECTED_COLUMNS:
        return False, "CSV columns do not match the expected format."
    # Check data types roughly
    try:
        df['Attendance (%)'] = df['Attendance (%)'].astype(float)
        for col in EXPECTED_COLUMNS[2:]:
            df[col] = df[col].astype(float)
    except ValueError:
        return False, "Invalid data types in CSV."
    return True, df

def process_data(df):
    # Use the function from student.py
    df, stats, model, subject_cols = process_student_data(df)

    # Graphs
    graphs = {}

    # Scatter Plot with Trend
    fig1 = go.Figure()
    
    # Convert NumPy arrays to lists for JSON serialization
    x_data = df['Attendance (%)'].tolist()
    y_data = df['Percentage'].tolist()
    trend_line = model.predict(df[['Attendance (%)']].values).flatten().tolist()
    
    fig1.add_trace(go.Scatter(
        x=x_data,
        y=y_data,
        mode='markers',
        name='Data'
    ))
    
    fig1.add_trace(go.Scatter(
        x=x_data,
        y=trend_line,
        mode='lines',
        name='Trend'
    ))
    
    fig1.update_layout(
        title='Attendance vs Performance',
        xaxis_title='Attendance (%)',
        yaxis_title='Percentage',
        height=400
    )
    
    # Convert the figure to a dictionary for JSON serialization
    graphs['scatter'] = fig1.to_dict()

    # Bar Chart
    fig2 = go.Figure()
    fig2.add_trace(go.Bar(
        x=df['Student'].tolist(),
        y=df['Percentage'].tolist(),
        name='Percentage'
    ))
    fig2.update_layout(
        title='Average Marks (Percentage) vs Students',
        xaxis_title='Student',
        yaxis_title='Percentage',
        height=400
    )
    graphs['bar'] = fig2.to_dict()

    # Histogram
    fig3 = go.Figure()
    fig3.add_trace(go.Histogram(
        x=df['Percentage'].tolist(),
        nbinsx=10,
        name='Count',
        marker=dict(
            color='rgba(55, 128, 191, 0.7)',  # Semi-transparent blue
            line=dict(
                color='rgba(0, 0, 0, 0.8)',   # Dark border
                width=1.5                     # Border width
            )
        )
    ))
    fig3.update_layout(
        title='Student Performance Analysis',
        xaxis_title='Percentage',
        yaxis_title='Count',
        height=400,
        plot_bgcolor='rgba(0,0,0,0.05)',     # Light gray background
        xaxis=dict(showgrid=True, gridcolor='rgba(0,0,0,0.1)'),
        yaxis=dict(showgrid=True, gridcolor='rgba(0,0,0,0.1)')
    )
    graphs['hist'] = fig3.to_dict()

    # Pie Chart
    pass_count = int((df['Percentage'] >= 50).sum())  # Convert to native Python int
    fail_count = int(len(df) - pass_count)  # Convert to native Python int
    
    fig4 = go.Figure()
    fig4.add_trace(go.Pie(
        values=[pass_count, fail_count],
        labels=['Pass', 'Fail'],
        name='Pass/Fail',
        textinfo='label+percent',
        hoverinfo='label+value',
        showlegend=True
    ))
    
    fig4.update_layout(
        title='Student Summary: Pass vs Fail',
        height=400,
        margin=dict(t=50, b=0, l=0, r=0)
    )
    
    graphs['pie'] = fig4.to_dict()

    return {
        'df': df.to_dict(orient='records'),
        'stats': stats,
        'graphs': graphs
    }

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        csv_data = None
        if 'file' in request.files and request.files['file'].filename:
            file = request.files['file']
            if file.filename.endswith('.csv'):
                csv_data = file.read().decode('utf-8')
            else:
                return render_template('index.html', error="Please upload a CSV file.", sample_csv=SAMPLE_CSV)
        elif 'csv_text' in request.form and request.form['csv_text'].strip():
            csv_data = request.form['csv_text']
        else:
            return render_template('index.html', error="Please upload a file or paste CSV data.", sample_csv=SAMPLE_CSV)

        try:
            df = pd.read_csv(io.StringIO(csv_data))
            valid, result = validate_csv(df)
            if not valid:
                return render_template('index.html', error=result, sample_csv=SAMPLE_CSV)
            data = process_data(result)
            return render_template('results.html', data=data)
        except Exception as e:
            return render_template('index.html', error=f"Error processing CSV: {str(e)}", sample_csv=SAMPLE_CSV)

    return render_template('index.html', sample_csv=SAMPLE_CSV)

if __name__ == '__main__':
    app.run(debug=True)
