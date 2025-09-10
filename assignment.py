import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris

print("***"*25)
print("Task 1: Load and explore the dataset")
print("***"*25)
# loading the data
try:
    iris_data = load_iris()
    print("Features in the dataset include:")
    print(iris_data.feature_names)
except:
    print("File not found")

# storing the data in a dataframe
data = pd.DataFrame(data=iris_data.data,columns=iris_data.feature_names)
data['species'] = iris_data.target
data['species'] = data['species'].map({0: 'setosa', 1: 'versicolor', 2: 'virginica'})  
print("----"*25)

# Displaying the first few rows
print("Displaying the first few rows of the dataset")
print(data.head())
print("----"*25)


# More exploration
print("Checking the data types:")
print(data.dtypes)
print("->All the variables are float variables.")
print("----"*25)



print("Checking for missing values:")
print(data.isnull().sum())
print(f"->The dataset does not contain any missing values")
print("****"*25)

print("Task 2: Basic Data Analysis")
print("****"*25)

# Basic statistics
print("Basic statistics of the numeric columns")
print(data.describe())
print("----"*25)

# Groups on a categorical column
print("Mean of each feature grouped by species:")
grouped_means = data.groupby("species").mean()
print(grouped_means)
print("Findings:")
print("-> Virginica has the largest values for sepal and petal measurements.")
print("-> Setosa has the smallest values for petal measurements.")

print("****"*25)
print("Task 3: Data Visualization")
print("****" * 25)

# === Visualization 1: Line Chart (Trends over samples for sepal length per species) ===
plt.figure(figsize=(8,5))
for sp in data['species'].unique():
    subset = data[data['species'] == sp]
    plt.plot(subset.index, subset['sepal length (cm)'], label=sp)
plt.title("Line Chart: Sepal Length Trend Across Samples")
plt.xlabel("Sample Index")
plt.ylabel("Sepal Length (cm)")
plt.legend()
plt.show()

# === Visualization 2: Bar Chart (Average Petal Length per Species) ===
plt.figure(figsize=(7,5))
sns.barplot(x="species", y="petal length (cm)", data=data, ci=None, palette="Set2")
plt.title("Bar Chart: Average Petal Length per Species")
plt.xlabel("Species")
plt.ylabel("Average Petal Length (cm)")
plt.show()

# === Visualization 3: Histogram (Distribution of Sepal Width) ===
plt.figure(figsize=(7,5))
plt.hist(data['sepal width (cm)'], bins=15, color="skyblue", edgecolor="black")
plt.title("Histogram: Distribution of Sepal Width")
plt.xlabel("Sepal Width (cm)")
plt.ylabel("Frequency")
plt.show()

# === Visualization 4: Scatter Plot (Sepal Length vs Petal Length) ===
plt.figure(figsize=(7,5))
sns.scatterplot(x="sepal length (cm)", y="petal length (cm)", hue="species", data=data, palette="Set1")
plt.title("Scatter Plot: Sepal Length vs Petal Length")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Petal Length (cm)")
plt.legend(title="Species")
plt.show()