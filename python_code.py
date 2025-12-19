



#=========================================
'''import all the necessary libraries'''
#=========================================
import pandas as pd
import numpy as np


import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, RobustScaler, OneHotEncoder, OrdinalEncoder
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from imblearn.pipeline import Pipeline
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix, roc_auc_score
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from xgboost import XGBClassifier
from feature_engine.outliers import Winsorizer
from imblearn.over_sampling import SMOTENC
import joblib
import sqlite3







#========================================== 
'''Upload the file'''
#==========================================

data = pd.read_csv(r"C:\Users\ADMIN\OneDrive\Documents\Data science\PROJECT_AISPRY\Smart Accident Risk Classification using Trafic signal and Signal data\Project_dataset.csv")
data

#================================
'''Basic overview and target distribution'''
#================================

print(f"shape of the data: ",data.shape)
print(f"Information of the data: ",data.info)
print(f"Description of the data: ",data.describe)
print(f"First 5 rows: ",data.head())
print(f"Last 10 rows: ",data.tail(10))
print(data['accident_occurred'].value_counts(normalize=True)) 

#=====================================
'''EDA'''
#=====================================

numeric_columns = data.select_dtypes(include = np.number).columns
numeric_columns

###1st,2nd moment business decission,skewness,kurtosis

results = {}
for col in numeric_columns:   
    results[col] = {
        "Mean (1st Moment)": data[col].mean(),
        "Median (1st Moment)": data[col].median(),
        "Mode (1st Moment)": data[col].mode()[0],
        "Variance (2nd Moment)": data[col].var(),
        "Standard Deviation (2nd Moment)": data[col].std(),
        "Range (2nd Moment)": data[col].max() - data[col].min(),
        "Skewness": data[col].skew(),
        "Kurtosis": data[col].kurt()
    }

# Convert results dictionary into a DataFrame 
results_df = pd.DataFrame(results).T
print(results_df)  

#==================================================
'''Data visualization'''
#====================================================

###Histogram
for col in numeric_columns:
    plt.figure(figsize=(6,4))
    plt.hist(data[col].dropna(), bins=30, color='skyblue', edgecolor='black')
    plt.title(f'Distribution of {col}')
    plt.xlabel(col)
    plt.ylabel('Frequency')
    plt.show()
#data is normal, skewed, or has outliers.


###Boxplot
for col in numeric_columns:
    plt.figure(figsize=(6,4))
    sns.boxplot(x=data[col], color='lightcoral')
    plt.title(f'Boxplot of {col}')
    plt.show()

#spotting outliers & spread.


##CorrelationHeatmap
plt.figure(figsize=(8,6))
sns.heatmap(data[numeric_columns].corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap of Numeric Features")
plt.show()

#how strongly two numeric columns are related.helps for feature selection and capture linear relationship

##Pair plot
sns.pairplot(data[numeric_columns])
plt.show()

#see relationships + distributions in one go.

##Skewness and Kurtosis

for col in numeric_columns:
    plt.figure(figsize=(6,4))
    sns.histplot(data[col].dropna(), kde=True, color='lightgreen')
    plt.title(f"{col} | Skew: {data[col].skew():.2f}, Kurtosis: {data[col].kurt():.2f}")
    plt.show()

#compare skewness and kurtosis

# Missing values heatmap
sns.heatmap(data.isnull(), cbar=False)
plt.show()

#==========================================
'''Feature Engineering: Extract datetime features'''
#==========================================

# Convert timestamp to datetime
data["timestamp"] = pd.to_datetime(data["timestamp"], errors="coerce")

# Extract features
data["hour_of_day"] = data["timestamp"].dt.hour
data["day_of_week"] = data["timestamp"].dt.dayofweek   # Monday=0, Sunday=6
data["month"] = data["timestamp"].dt.month
data["is_weekend"] = data["day_of_week"].apply(lambda x: 1 if x >= 5 else 0)
data.columns

#===================================================================
'''Feature selection: Remove irrelevant/ID/high missing columns'''
#===================================================================

cols_to_drop = ['location_id',
    'timestamp', 'latitude', 'longitude',
    'traffic_data_quality_flag', 'signal_data_quality_flag',
    'severity', 'vehicles_involved', 'cause','season'
]

df_reduced = data.drop(columns=cols_to_drop)
df_reduced = df_reduced.dropna(axis=1, thresh=int(0.2 * len(df_reduced)))  # drop cols >80% missing
df_reduced

# Drop rows with missing target labels
data = data.dropna(subset=['accident_occurred'])

#==========================================================================
'''Split X and y'''
#===========================================================================

X = df_reduced.drop(columns=['accident_occurred'])
y = df_reduced['accident_occurred']

#==========================================================================
'''SQL preprocessing (missing value)'''
#=========================================================================

conn = sqlite3.connect(':memory:')
data = pd.concat([X, y], axis=1)
data.to_sql("data", conn, index=False)
query = "SELECT COUNT(*), AVG(vehicle_count_per_hr), AVG(avg_speed_kmph) FROM data WHERE accident_occurred=1"
stats_accidents = pd.read_sql(query, conn)
print(stats_accidents)
conn.close()


#'''Accident rate by state'''

conn = sqlite3.connect(':memory:')
data = pd.concat([X, y], axis=1)
data.to_sql("data", conn, index=False)

state_accident_rate = pd.read_sql("""
SELECT state, 
       SUM(CASE WHEN accident_occurred = 1 THEN 1 ELSE 0 END) AS accidents,
       COUNT(*) AS total_records,
       1.0 * SUM(CASE WHEN accident_occurred = 1 THEN 1 ELSE 0 END) / COUNT(*) AS accident_rate
FROM data
GROUP BY state
ORDER BY accident_rate DESC
""", conn)
print(state_accident_rate)


#'''Average speed during accidents vs. no accident'''
conn = sqlite3.connect(':memory:')
data = pd.concat([X, y], axis=1)
data.to_sql("data", conn, index=False)

avg_speed_accident = pd.read_sql("""
SELECT accident_occurred, AVG(avg_speed_kmph) AS avg_speed
FROM data
GROUP BY accident_occurred
""", conn)
print(avg_speed_accident)


#''' Distribution of accidents by hour'''

conn = sqlite3.connect(':memory:')
data = pd.concat([X, y], axis=1)
data.to_sql("data", conn, index=False)

hourly_accidents = pd.read_sql("""
SELECT hour_of_day, 
       SUM(CASE WHEN accident_occurred = 1 THEN 1 ELSE 0 END) AS accidents, 
       COUNT(*) AS total, 
       1.0 * SUM(CASE WHEN accident_occurred = 1 THEN 1 ELSE 0 END) / COUNT(*) AS ratio
FROM data
GROUP BY hour_of_day
ORDER BY hour_of_day
""", conn)
print(hourly_accidents)


#'''Signal type and accident occurrence'''

conn = sqlite3.connect(':memory:')
data = pd.concat([X, y], axis=1)
data.to_sql("data", conn, index=False)
signal_type_acc = pd.read_sql("""
SELECT signal_status, 
       COUNT(*) AS total, 
       SUM(accident_occurred) AS accidents,
       AVG(accident_occurred) AS accident_rate
FROM data
GROUP BY signal_status
ORDER BY accident_rate DESC
""", conn)
print(signal_type_acc)


##'''Missing value counts per column using SQL'''

conn = sqlite3.connect(':memory:')
data = pd.concat([X, y], axis=1)
data.to_sql("data", conn, index=False)
missing_counts = pd.read_sql("""
SELECT 
    SUM(CASE WHEN green_duration_s IS NULL THEN 1 ELSE 0 END) AS missing_green,
    SUM(CASE WHEN red_duration_s IS NULL THEN 1 ELSE 0 END) AS missing_red,
    SUM(CASE WHEN yellow_duration_s IS NULL THEN 1 ELSE 0 END) AS missing_yellow
FROM data
""", conn)
print(missing_counts)

conn.close()


##=====================================================================
''' Python preprocessing'''
##=====================================================================


'''split data in to train and test'''

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

 ### Define numeric and categorical columns from X_train (only columns actually in training)To prevent data leacking
num_cols = X_train.select_dtypes(include=[np.number]).columns.tolist()
cat_cols = X_train.select_dtypes(include=['object', 'category', 'bool']).columns.tolist()


### Numerical pipeline
num_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("winsor", Winsorizer(capping_method="quantiles", tail="both", fold=0.05)),
    ("scaler", RobustScaler())
])

# Define ordinal and nominal lists within cat_cols detected on X_train
nominal_cols = [col for col in ["state", "road_type", "peak", "signal_status"] if col in cat_cols]
ordinal_cols = [col for col in ["enforcement_level", "lighting", "weather"] if col in cat_cols]


# Define the order for each ordinal column
enforcement_level_order = ["low","high","medium"]
lighting_order = ["Day","Night","Dusk/Dawn"]
weather_order = ["Rain","Clear","Thunderstorm"]



ordinal_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OrdinalEncoder(categories=[
        enforcement_level_order,lighting_order,weather_order
            
    ]))
])

# Nominal pipeline
nominal_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False))
])

# Combine into a single preprocessor
preprocessor = ColumnTransformer(transformers=[
    ("num", num_pipeline, num_cols),
    ("ord", ordinal_pipeline, ordinal_cols),
    ("nom", nominal_pipeline, nominal_cols)
], remainder='drop')



#===================================================================
'''Using SMOTENC for Imbalanced Dataset'''
#===================================================================
# SMOTENC needs categorical column indices (0-based indices after combining features)
cat_indices_for_smote = [X.columns.get_loc(col) for col in cat_cols]

#===================================================================
'''Define Models'''
#===================================================================
models = {
    "LogisticRegression": LogisticRegression(max_iter=1000, random_state=42),
    "DecisionTree": DecisionTreeClassifier(random_state=42),
    "RandomForest": RandomForestClassifier(random_state=42, n_estimators=200),
    "GradientBoosting": GradientBoostingClassifier(random_state=42, n_estimators=200),
    "SVM": SVC(probability=True, random_state=42),
    "XGBoost": XGBClassifier(eval_metric="logloss", use_label_encoder=False, random_state=42)
}

#===================================================================
'''Train and Evaluate'''
#===================================================================
results = {}

for name, model in models.items():
    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("smote", SMOTENC(categorical_features=cat_indices_for_smote, random_state=42)),
        ("classifier", model)
    ])
    
    # Train
    pipeline.fit(X_train, y_train)
    y_pred = pipeline.predict(X_test)

    # Accuracy
    acc = accuracy_score(y_test, y_pred)
    results[name] = acc
    
    print(f"\n========== {name} ==========")
    print("Accuracy:", round(acc, 4))
    print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
    print(classification_report(y_test, y_pred))
    
    # ROC-AUC
    if len(np.unique(y)) == 2:
        try:
            y_prob = pipeline.predict_proba(X_test)[:, 1]
            auc_score = roc_auc_score(y_test, y_prob)
            print("ROC-AUC Score:", round(auc_score, 4))
        except:
            print("ROC-AUC not available")
    
    # Cross-validation
    cv_scores = cross_val_score(pipeline, X, y, cv=5, scoring='accuracy')
    print("Cross-Validation Mean Accuracy:", round(np.mean(cv_scores), 4))

# Best model
best_model = max(results, key=results.get)
print("\nBest Model:", best_model, "with Accuracy:", round(results[best_model], 4))

#===================================================================
'''Finalize and Save Best Model'''
#===================================================================
final_model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=200, max_depth=None, random_state=42, n_jobs=-1
    ))
])

final_model.fit(X_train, y_train)

# Evaluate
y_pred = final_model.predict(X_test)
print("\nFinal Model Results:")
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
print(classification_report(y_test, y_pred))

# Save model
joblib.dump(final_model, "random_forest_model.pkl")
print("\nModel saved successfully!")

#===================================================================
'''Load Model and Predict on New Data'''
#===================================================================
loaded_model = joblib.load(
    r"C:\Users\ADMIN\OneDrive\Documents\Data science\PROJECT_AISPRY\Smart Accident Risk Classification using Trafic signal and Signal data\random_forest_model.pkl"
)

test_data = pd.read_csv(
    r"C:\Users\ADMIN\OneDrive\Documents\Data science\PROJECT_AISPRY\Smart Accident Risk Classification using Trafic signal and Signal data\Test_dataset.csv"
)

# Create features in test data
test_data["timestamp"] = pd.to_datetime(test_data["timestamp"], errors="coerce")
test_data["month"] = test_data["timestamp"].dt.month
test_data["is_weekend"] = test_data["timestamp"].dt.dayofweek >= 5
test_data["hour_of_day"] = test_data["timestamp"].dt.hour

# Predict
predictions = loaded_model.predict(test_data)
test_data["predicted_accident_occurred"] = predictions

# Save predictions
test_data.to_csv("Test_dataset_with_predictions.csv", index=False)
print("\nPredictions saved to Test_dataset_with_predictions.csv")