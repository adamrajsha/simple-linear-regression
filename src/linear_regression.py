import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error

EXCEL_FILE_PATH = "DATA.xlsx"
SHEET_NAME = "Analisis Korelasi"

raw_df = pd.read_excel(EXCEL_FILE_PATH, sheet_name=SHEET_NAME, header=6)
df = raw_df.iloc[:10, 1:4].copy()
df.columns = ["Tahun", "Produksi_Minyak_Juta_Barel", "Muat_Ratus_Ton"]
df = df.astype(float)

INDEPENDENT_VARS = ["Muat_Ratus_Ton"]
DEPENDENT_VAR = "Produksi_Minyak_Juta_Barel"

DUMMY_INPUT = [[80.0]]

X = df[INDEPENDENT_VARS]
y = df[DEPENDENT_VAR]

model = LinearRegression()
model.fit(X, y)

intercept = model.intercept_
slope = model.coef_[0]
y_pred = model.predict(X)
r2 = r2_score(y, y_pred)
rmse = np.sqrt(mean_squared_error(y, y_pred))

print("=== HASIL MODEL REGRESI LINEAR ===")
print(f"Formula: Y = {intercept:.4f} + {slope:.4f} * X")
print(f"Intercept (b0) : {intercept:.4f}")
print(f"Slope (b1)     : {slope:.4f}")
print(f"R-squared (R2) : {r2:.4f}")
print(f"RMSE           : {rmse:.4f}\n")

dummy_df = pd.DataFrame(DUMMY_INPUT, columns=INDEPENDENT_VARS)
predicted_y = model.predict(dummy_df)[0]

print("=== CONTOH PREDIKSI DATA DUMMY ===")
print(f"Input X (Muat Pelabuhan Dumai)         = {DUMMY_INPUT[0][0]} ratus ton")
print(f"Prediksi Y (Produksi Minyak Prov. Riau) = {predicted_y:.4f} Juta Barel")
