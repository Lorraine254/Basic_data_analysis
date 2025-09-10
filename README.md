Iris Dataset Analysis and Visualization
📌 Overview

This project demonstrates basic data analysis and visualization using the Iris dataset, a classic dataset in machine learning. The analysis involves:

Loading and exploring the dataset.

Performing grouping operations on a categorical column (species) to compute the mean of numerical columns.

Creating four different types of visualizations with proper customization.

Both Matplotlib and Seaborn are used for plotting, ensuring clarity and visual appeal.

📂 Tasks Completed
🔹 Task 1: Load and Explore the Dataset

Loaded the Iris dataset from sklearn.datasets.load_iris().

Converted it into a Pandas DataFrame.

Checked column data types and missing values.

Verified that the dataset is clean (no missing values).

🔹 Task 2: Basic Data Analysis

Calculated basic descriptive statistics (mean, median, quartiles).

Grouped the dataset by species and computed mean values of numeric columns.

Finding:

- Setosa generally has the smallest sepal and petal measurements.

- Virginica has the largest values across most features.

- Versicolor lies in between.

🔹 Task 3: Data Visualization

Created four visualizations to highlight insights:

- Line Chart – Sepal length trends across samples, grouped by species.

- Bar Chart – Average petal length per species.

- Histogram – Distribution of sepal width.

- Scatter Plot – Relationship between sepal length and petal length, colored by species.

- Each plot has titles, axis labels, and legends for clarity.

📊 Example Visual Insights

- The scatter plot shows that Setosa is clearly separable from the other two species, while Versicolor and Virginica overlap more.

- The histogram reveals that sepal width is relatively normally distributed but with higher variation in Setosa.

- The bar chart confirms petal length as a strong differentiator between species.