import pandas as pd
import joblib
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

# Load Excel file
df = pd.read_excel("co2_filtered.xlsx", engine='openpyxl')

# Encode Make column
le = LabelEncoder()
df['Make_num'] = le.fit_transform(df['Make'])

# Features and target
X = df[['Make_num', 'Engine Size(L)']]
y = df[['CO2 Emissions(g/km)']]

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Save model
joblib.dump(model, 'model/co2_model.pkl')
print("✅ Model trained and saved as co2_model.pkl")
