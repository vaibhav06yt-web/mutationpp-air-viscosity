import pandas as pd
import matplotlib.pyplot as plt

# 1. Read the data file
# Use sep=r'\s+' to handle any number of spaces or tabs as the separator
# If your file is definitely comma-separated, use sep=','
try:
    df = pd.read_csv('viscosity_data2.txt', sep=r'\s+')
except FileNotFoundError:
    print("Error: Could not find 'viscosity_data2.txt'. Please check the filename.")
    exit()

# 2. Clean the column names (removes any hidden spaces from the headers)
df.columns = df.columns.str.strip()

# 3. Debug: Print the column names to the terminal so you can see them
print("Columns found in file:", df.columns.tolist())

# 4. Set the X-axis to be the FIRST column in the file (Temperature)
x_axis_name = df.columns[0]

# 5. Make sure all data is numeric (just in case)
df[x_axis_name] = pd.to_numeric(df[x_axis_name], errors='coerce')
for col in df.columns[1:]:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# Set up the figure
plt.figure(figsize=(14, 8))

# 6. Plot each species (skipping the first column, which is the X-axis)
for column in df.columns[1:]:
    plt.plot(df[x_axis_name], df[column], label=column, linewidth=2)

# Configure the plot
plt.xscale('linear')
plt.yscale('log')
plt.xlabel('Temperature (K)', fontsize=12)
plt.ylabel('Dynamic Viscosity (Pa·s)', fontsize=12)
plt.title('Species Viscosities vs Temperature', fontsize=14)
plt.grid(True, which="both", ls="--", alpha=0.6)

# Force the X-axis to display the correct range
plt.xlim(0, 20000) 

plt.legend(title="Species", bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=10)
plt.tight_layout()
plt.show()