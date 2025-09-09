import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris

# Set a style for the plots for better aesthetics
sns.set_theme(style="whitegrid")

# Task 1: Data Loading, Exploration, and Cleaning

# Load the Iris dataset from scikit-learn
print("### Task 1: Data Loading and Exploration ###")
print("-" * 40)
print("Loading Iris dataset...")

# load_iris() returns a dictionary-like object. We'll convert it to a DataFrame.
iris = load_iris()
df = pd.DataFrame(data=iris.data, columns=iris.feature_names)

# The 'target' column contains numerical labels (0, 1, 2) for each species.
# We'll map these to their actual names for better readability and analysis.
df['species'] = iris.target
df['species_name'] = df['species'].map({0: 'setosa', 1: 'versicolor', 2: 'virginica'})

# Display the first few rows to inspect the data
print("\nFirst 5 rows of the dataset:")
print(df.head())

# Explore the structure of the dataset
print("\nDataset information (data types and missing values):")
df.info()

# Cleaning the dataset: Handling missing values
# The Iris dataset is a clean dataset and has no missing values.
# However, if there were missing values, it could be handled using one of these methods:
# df.fillna(method='ffill', inplace=True)  # Forward fill
# df.fillna(df.mean(), inplace=True)       # Fill with mean (for numerical columns)
# df.dropna(inplace=True)                   # Drop rows with missing values

print("\nData Cleaning Status: No missing values found in this dataset.")
print("=" * 40)


# Task 2: Basic Data Analysis

print("\n### Task 2: Basic Data Analysis ###")
print("-" * 40)

# Compute basic statistics for numerical columns
print("Statistical summary of numerical columns:")
print(df.describe())

# Interpretation:
# The `describe()` method gives us a quick overview. We can see the average
# sepal length is around 5.84 cm, while the average petal length is 3.76 cm.
# The standard deviation tells us about the spread of the data. For example,
# the petal width has a smaller standard deviation, suggesting less variability.

# Perform groupings on the 'species_name' and compute the mean of numerical columns
print("\nMean of numerical features grouped by species:")
species_grouped_stats = df.groupby('species_name')[iris.feature_names].mean()
print(species_grouped_stats)

# Interpretation:
# This grouping shows clear differences between the species.
# - 'setosa' has the smallest petal length and width.
# - 'virginica' has the largest sepal length, petal length, and petal width.
# - 'versicolor' is in between the other two species for most features.
# This pattern suggests that petal length and width are strong indicators for
# differentiating between the three species.
print("=" * 40)


# Task 3: Data Visualization

print("\n### Task 3: Data Visualization ###")
print("-" * 40)

# Line Chart: Visualize the trend of features (using index as proxy for time)
plt.figure(figsize=(10, 6))
plt.plot(df['sepal length (cm)'], label='Sepal Length')
plt.plot(df['sepal width (cm)'], label='Sepal Width')
plt.plot(df['petal length (cm)'], label='Petal Length')
plt.plot(df['petal width (cm)'], label='Petal Width')
plt.title('Feature Measurements Over Dataset Index')
plt.xlabel('Data Point Index')
plt.ylabel('Measurement (cm)')
plt.legend()
plt.show()
print("Displayed line chart showing feature trends.")

# Bar Chart: Comparison of average petal length per species
plt.figure(figsize=(8, 6))
sns.barplot(x='species_name', y='petal length (cm)', data=df, errorbar=None)
plt.title('Average Petal Length by Species')
plt.xlabel('Species')
plt.ylabel('Average Petal Length (cm)')
plt.show()
print("Displayed bar chart comparing average petal length per species.")

# Histogram: Distribution of sepal length
plt.figure(figsize=(8, 6))
sns.histplot(df['sepal length (cm)'], kde=True, bins=15, color='teal')
plt.title('Distribution of Sepal Length')
plt.xlabel('Sepal Length (cm)')
plt.ylabel('Frequency')
plt.show()
print("Displayed histogram of sepal length distribution.")

# Scatter Plot: Relationship between sepal length and petal length
plt.figure(figsize=(10, 8))
sns.scatterplot(
    x='sepal length (cm)', 
    y='petal length (cm)', 
    hue='species_name', 
    data=df, 
    s=100
)
plt.title('Sepal Length vs. Petal Length by Species')
plt.xlabel('Sepal Length (cm)')
plt.ylabel('Petal Length (cm)')
plt.legend(title='Species')
plt.show()
print("Displayed scatter plot of sepal vs. petal length.")
