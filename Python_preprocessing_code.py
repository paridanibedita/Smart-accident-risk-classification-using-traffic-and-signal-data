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
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix, roc_auc_score
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from xgboost import XGBClassifier
from feature_engine.outliers import Winsorizer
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


