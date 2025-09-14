import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Books.csv")

data = {
    "Age": [15, 16, 16, 17, 18, 18, 18, 19],
    "Height": [150, 160, 165, 170, 172, 168, 174, 180],
    "Weight": [50, 55, 54, 60, 62, 59, 65, 70]
}
df = pd.DataFrame(data)

print("Data Distribution Measures:\n")
for column in df.select_dtypes(include=['number']).columns:
    col_data = df[column]
    print(f"{column}:")
    print(f"  Range = {col_data.max() - col_data.min()}")
    print(f"  Variance = {col_data.var()}")
    print(f"  Standard Deviation = {col_data.std()}")
    print(f"  Q1 = {col_data.quantile(0.25)}")
    print(f"  Q2 (Median) = {col_data.median()}")
    print(f"  Q3 = {col_data.quantile(0.75)}\n")

for column in df.select_dtypes(include=['number']).columns:
    plt.figure(figsize=(10,4))
    
    plt.subplot(1,2,1)
    sns.histplot(df[column], kde=True, bins=6)
    plt.title(f"Histogram of {column}")
    
    plt.subplot(1,2,2)
    sns.boxplot(x=df[column])
    plt.title(f"Boxplot of {column}")
    
    plt.tight_layout()
    plt.show()
