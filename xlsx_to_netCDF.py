import pandas as pd
import sys

# Load the Excel file
# Note: Use 'r' before the string to prevent path syntax errors
df = pd.read_excel(sys.argv[1],  sheet_name='netCDF_format')

# View the first 5 rows
print(df.head())

samples = ~df.sample_qc.isna()

print('depths:')
print(df.depth_nominal[samples])
print()

exclude = [0, 1, 2, 4, 5, 6, 9, 10, 11, 12]
data_df = df.iloc[:, [i for i in range(df.shape[1]) if i not in exclude]]

print('data:')
print(data_df)
print()

sample_df = data_df[samples]

print('samples:')
print(sample_df)
print()


unique_depths = df[samples].drop_duplicates(subset=['depth_nominal']).depth_nominal

print('unique depth:')
print(unique_depths)
print()

metadata = ~df.metadata.isna()

metadata_df = df[metadata]

print('metadata:')
print(metadata_df)

