# Student Performance Analysis System

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-2.0.1-green.svg)
![Pandas](https://img.shields.io/badge/Pandas-1.3.0-blueviolet.svg)
![Plotly](https://img.shields.io/badge/Plotly-5.3.1-ff69b4.svg)

A web-based application that analyzes student performance data, providing insightful visualizations and statistics. This tool helps educators and administrators understand student performance patterns, attendance correlations, and overall class statistics through interactive charts and reports.

## 🌟 Features

- **Interactive Visualizations**: Beautiful and responsive charts showing various aspects of student performance
- **Performance Analysis**: Detailed statistics on student grades and attendance
- **Pass/Fail Prediction**: Quick overview of class performance with pass/fail distribution
- **User-Friendly Interface**: Simple and intuitive web interface for easy data upload and analysis
- **Responsive Design**: Works on both desktop and mobile devices

## 🛠️ Tech Stack

- **Backend**: Python 3.8+
- **Web Framework**: Flask
- **Data Processing**: Pandas, NumPy
- **Visualization**: Plotly
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Dependency Management**: pip/requirements.txt

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- Python 3.8 or higher
- pip (Python package manager)
- Web browser (Chrome, Firefox, Safari, or Edge)

## 🚀 Getting Started

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/student-performance-analysis.git
   cd student-performance-analysis
   ```

2. **Create and activate a virtual environment**
   ```bash
   # On Windows
   python -m venv venv
   .\venv\Scripts\activate

   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

1. **Start the Flask development server**
   ```bash
   python app.py
   ```

2. **Open your web browser** and navigate to:
   ```
   http://127.0.0.1:5000/
   ```

## 📊 Data Format

The application expects a CSV file with the following columns:
- `Student`: Student name or ID
- `Attendance (%)`: Attendance percentage (0-100)
- Subject columns (e.g., `Math`, `Science`, `English`): Marks obtained in each subject

Example:
```
Student,Attendance (%),Math,Science,English
John Doe,85,78,85,92
Jane Smith,92,88,94,89
```

## 🖥️ How to Use

1. **Upload Data**
   - Click on "Choose File" and select your student data CSV file
   - Click "Upload and Analyze" to process the data

2. **View Results**
   - The dashboard will display various visualizations:
     - **Attendance vs Performance**: Scatter plot showing correlation between attendance and overall percentage
     - **Average Marks**: Bar chart displaying each student's average performance
     - **Performance Distribution**: Histogram showing class performance distribution
     - **Pass/Fail Analysis**: Pie chart showing pass/fail ratio

3. **Download Results**
   - Use the "Download Analysis" button to save the analysis as a CSV file

## 📝 Notes

- The application uses a simple threshold of 50% to determine pass/fail status
- All visualizations are interactive - hover over elements to see detailed information
- The system automatically handles missing or invalid data points

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with ❤️ using Python and Flask
- Special thanks to the open-source community for their amazing libraries
