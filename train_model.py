import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
from imblearn.over_sampling import SMOTE
import joblib

# 1. Load dataset
dataset_path = "web_attacks_balanced.csv"
print(f"Loading dataset from: {dataset_path}")
data = pd.read_csv(dataset_path)

# 2. Define the target column and selected features
target_column = "Label"
selected_features = [
    'Flow Duration',
    'Total Fwd Packets',
    'Total Backward Packets',
    'Total Length of Fwd Packets'
]

# Ensure the target column and selected features are in the dataset
if target_column not in data.columns:
    raise ValueError(f"Target column '{target_column}' not found in dataset.")
for feature in selected_features:
    if feature not in data.columns:
        raise ValueError(f"Selected feature '{feature}' not found in dataset.")

# 3. Prepare data with only selected features
X = data[selected_features]
y = data[target_column]

# 4. Split train-test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. Handle imbalance using SMOTE
print("Applying SMOTE to balance classes...")
smote = SMOTE(random_state=42)
X_train_smote, y_train_smote = smote.fit_resample(X_train, y_train)

# 6. Train RandomForestClassifier
print("Training RandomForestClassifier...")
model = RandomForestClassifier(random_state=42)
model.fit(X_train_smote, y_train_smote)

# 7. Save the trained model to root and CYBER_PROJECT
model_name = 'random_forest_model_4_features.joblib'
print(f"Saving model to root: {model_name}")
joblib.dump(model, model_name)

cyber_project_path = os.path.join('CYBER_PROJECT', model_name)
print(f"Saving model to CYBER_PROJECT: {cyber_project_path}")
joblib.dump(model, cyber_project_path)

# 8. Predict and evaluate
y_pred = model.predict(X_test)
print("\nAccuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))
