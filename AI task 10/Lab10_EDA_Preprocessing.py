import pandas as pd
import matplotlib.pyplot as plt

# Upload Iris.csv to the Colab session before running.
df = pd.read_csv('/content/Iris.csv')

print('Shape:', df.shape)
print('Columns:', df.columns.tolist())
df.info()
print(df.describe(include='all'))
print('Missing values:\n', df.isnull().sum())
print('Duplicate rows:', df.duplicated().sum())
print('Species counts:\n', df['Species'].value_counts())

df['Species'].value_counts().plot(kind='bar')
plt.title('Iris Species Distribution')
plt.xlabel('Species')
plt.ylabel('Number of Records')
plt.tight_layout()
plt.show()

clean_df = df.copy()
original_rows = len(clean_df)
duplicates_removed = int(clean_df.duplicated().sum())
clean_df = clean_df.drop_duplicates().copy()

for col in clean_df.select_dtypes(include='number').columns:
    clean_df[col] = pd.to_numeric(clean_df[col], errors='coerce')
for col in clean_df.select_dtypes(include='object').columns:
    clean_df[col] = clean_df[col].astype('string').str.strip()

for col in clean_df.columns:
    if clean_df[col].isnull().any():
        if pd.api.types.is_numeric_dtype(clean_df[col]):
            clean_df[col] = clean_df[col].fillna(clean_df[col].median())
        else:
            mode_values = clean_df[col].mode(dropna=True)
            clean_df[col] = clean_df[col].fillna(mode_values.iloc[0] if len(mode_values) else 'Unknown')

species_codes = {name: code for code, name in enumerate(sorted(clean_df['Species'].dropna().unique()))}
clean_df['Species_Encoded'] = clean_df['Species'].map(species_codes)
clean_df.to_csv('/content/Iris_Processed.csv', index=False)

print('Original rows:', original_rows)
print('Duplicates removed:', duplicates_removed)
print('Processed rows:', len(clean_df))
print('Remaining missing values:', int(clean_df.isnull().sum().sum()))
print('Encoding map:', species_codes)
print('Saved: /content/Iris_Processed.csv')
