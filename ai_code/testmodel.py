import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Load dataset again
data = pd.read_csv("vehicle_maintenance_data.csv")

# Same preprocessing (MUST be exactly same as training)
data['Last_Service_Date'] = pd.to_datetime(data['Last_Service_Date'], errors="coerce")
data['Warranty_Expiry_Date'] = pd.to_datetime(data['Warranty_Expiry_Date'], errors="coerce")

current_date = pd.Timestamp.today()

data['Last_Service_Year'] = data['Last_Service_Date'].dt.year
data['Last_Service_Month'] = data['Last_Service_Date'].dt.month
data["Days_Since_Last_Service"] = (current_date - data["Last_Service_Date"]).dt.days
data["Warranty_Remaining_Days"] = (data["Warranty_Expiry_Date"] - current_date).dt.days

data.drop(["Last_Service_Date", "Warranty_Expiry_Date"], axis=1, inplace=True)

# Encode
data = pd.get_dummies(data, drop_first=True)

# Define X and y
X = data.drop("Need_Maintenance", axis=1)
y = data["Need_Maintenance"]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Load saved model
model = joblib.load("service_model.pkl")

# Predict
y_pred = model.predict(X_test)

# Evaluate
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))
print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))