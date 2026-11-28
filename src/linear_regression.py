import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error

# ==========================================
# 1. DATA (EDIT NANTI)
# ==========================================
EXCEL_FILE_PATH = "data/dataset.xlsx"
SHEET_NAME = 0  # 0 for the first sheet, or use the exact sheet name e.g. "Sheet1"

# Replace these with the exact column headers from your friend's Excel file
INDEPENDENT_VARS = ["X1", "X2"]  # Can be 1 variable (Simple) or multiple (Multiple Linear Regression)
DEPENDENT_VAR = "Y"

# Replace with dummy values matching the order of INDEPENDENT_VARS for prediction
DUMMY_INPUT = [[10.0, 5.0]]  # Example: X1 = 10.0, X2 = 5.0


# ==========================================
# 2. LOAD & CLEAN DATA
# ==========================================
def load_data(filepath, sheet):
    df = pd.read_excel(filepath, sheet_name=sheet)
    # Drop rows with missing values in the target columns
    df = df.dropna(subset=INDEPENDENT_VARS + [DEPENDENT_VAR])
    return df


# ==========================================
# 3. TRAIN LINEAR REGRESSION MODEL
# ==========================================
def run_regression():
    df = load_data(EXCEL_FILE_PATH, SHEET_NAME)
    
    X = df[INDEPENDENT_VARS]
    y = df[DEPENDENT_VAR]

    model = LinearRegression()
    model.fit(X, y)

    # Extract parameters
    intercept = model.intercept_
    coefficients = model.coef_
    y_pred_train = model.predict(X)
    r2 = r2_score(y, y_pred_train)
    rmse = np.sqrt(mean_squared_error(y, y_pred_train))

    # ==========================================
    # 4. DISPLAY FORMULA & MODEL METRICS
    # ==========================================
    print("=== LINEAR REGRESSION MODEL RESULTS ===")
    terms = [f"({coef:.4f} * {var})" for coef, var in zip(coefficients, INDEPENDENT_VARS)]
    formula = f"{DEPENDENT_VAR} = {intercept:.4f} + " + " + ".join(terms)
    
    print(f"Regression Formula:\n  {formula}\n")
    print(f"Intercept (b0) : {intercept:.4f}")
    for var, coef in zip(INDEPENDENT_VARS, coefficients):
        print(f"Slope ({var})     : {coef:.4f}")
    print(f"R-squared (R²) : {r2:.4f}")
    print(f"RMSE           : {rmse:.4f}\n")

    # ==========================================
    # 5. DUMMY DATA PREDICTION
    # ==========================================
    dummy_df = pd.DataFrame(DUMMY_INPUT, columns=INDEPENDENT_VARS)
    predicted_y = model.predict(dummy_df)[0]

    print("=== DUMMY DATA PREDICTION ===")
    for var, val in zip(INDEPENDENT_VARS, DUMMY_INPUT[0]):
        print(f"Input {var} = {val}")
    print(f"Predicted {DEPENDENT_VAR} = {predicted_y:.4f}")


if __name__ == "__main__":
    run_regression()
