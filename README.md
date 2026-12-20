# Algerian Forest Fires Predictor

## About the Project
Algerian Forest Fires Predictor is a machine learning web application that predicts the **Fire Weather Index (FWI)** using weather and fire-weather observations. Users enter the required environmental values through a web form and receive an FWI prediction.

## Technologies Used
- Python
- Flask
- NumPy and Pandas
- Scikit-learn
- HTML
- Ridge Regression

## Input Features
The prediction form uses the following inputs:
- Temperature
- Relative Humidity (RH)
- Wind Speed (Ws)
- Rain
- Fine Fuel Moisture Code (FFMC)
- Duff Moisture Code (DMC)
- Initial Spread Index (ISI)
- Classes
- Region

## Machine Learning Workflow
1. Clean and explore the Algerian Forest Fires dataset.
2. Prepare the input features and target value (FWI).
3. Split the data into training and testing sets.
4. Select features and scale the input data using `StandardScaler`.
5. Train a Ridge Regression model.
6. Save the trained model and scaler as pickle files.
7. Use Flask to collect user inputs and display predictions.

## Project Structure
```text
Algerian_Forest_Fires_Predictor/
├── application.py
├── models/
│   ├── ridge.pkl
│   └── scaler.pkl
├── notebooks/
│   ├── Algerian_forest_fires_cleaned.csv
│   ├── datacleaning_EDA.ipynb
│   └── model.ipynb
├── templates/
│   ├── home.html
│   └── index.html
└── README.md
```

## Installation and Setup

1. Clone the repository:
   ```bash
   git clone <your-repository-url>
   ```

2. Move into the project folder:
   ```bash
   cd Algerian_Forest_Fires_Predictor
   ```

3. Install the required libraries:
   ```bash
   pip install flask numpy pandas scikit-learn
   ```

4. Run the application:
   ```bash
   python application.py
   ```

5. Open the following URL in your browser:
   ```text
   http://127.0.0.1:5000/
   ```

## Model Output
The application predicts the Fire Weather Index (FWI) based on the values entered by the user.

## Note
This project is intended for learning and demonstration purposes. Predictions are estimates and should not be treated as a substitute for official fire-risk assessments.
