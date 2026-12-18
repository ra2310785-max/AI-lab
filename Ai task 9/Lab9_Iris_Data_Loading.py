import pandas as pd

# Load the CSV dataset
# Keep Iris.csv in the same folder as this Python file / notebook.
df = pd.read_csv("Iris.csv")

# Display the first five rows
print("FIRST FIVE ROWS")
print(df.head())

# Display the last five rows
print("\nLAST FIVE ROWS")
print(df.tail())

# Print number of rows and columns
print("\nDATASET SHAPE (rows, columns)")
print(df.shape)

# Print all column names
print("\nCOLUMN NAMES")
print(df.columns.tolist())

# Select the prediction target and input features
target = "Species"
features = ["SepalLengthCm", "SepalWidthCm", "PetalLengthCm", "PetalWidthCm"]
print("\nPREDICTION TARGET")
print(target)
print("\nINPUT FEATURES")
print(features)

# One simple data-quality / edge-case check
print("\nMISSING VALUES IN EACH COLUMN")
print(df.isnull().sum())
