import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load dataset
data = pd.read_csv("vehicle_maintenance_data.csv")

# Convert to datetime
data['Last_Service_Date'] = pd.to_datetime(data['Last_Service_Date'], errors="coerce")
data['Warranty_Expiry_Date'] = pd.to_datetime(data['Warranty_Expiry_Date'], errors="coerce")

# Create date features
current_date = pd.Timestamp.today()

data['Last_Service_Year'] = data['Last_Service_Date'].dt.year
data['Last_Service_Month'] = data['Last_Service_Date'].dt.month
data["Days_Since_Last_Service"] = (current_date - data["Last_Service_Date"]).dt.days
data["Warranty_Remaining_Days"] = (data["Warranty_Expiry_Date"] - current_date).dt.days

# Drop original date columns
data.drop(["Last_Service_Date", "Warranty_Expiry_Date"], axis=1, inplace=True)

# Encode categorical columns
data = pd.get_dummies(data, drop_first=True)

# Define X and y
X = data.drop("Need_Maintenance", axis=1)
y = data["Need_Maintenance"]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Save model AND columns
joblib.dump(model, "service_model.pkl")
joblib.dump(X.columns, "model_columns.pkl")

print("Model trained and saved successfully!")