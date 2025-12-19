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