import pandas as pd
import matplotlib.pyplot as plt

# Load the data, skipping the first row (header) to avoid column alignment issues with spaces in the header names
df = pd.read_csv('viscosity_data3.txt', sep=r'\s+', skiprows=1, names=['T_K', 'mu_Pa_s', 'mu_cP'])

# Initialize the plot
plt.figure(figsize=(10, 6))

# Plot the viscosity in Pa-s against Temperature
plt.plot(df['T_K'], df['mu_Pa_s'], linewidth=2, color='blue', label='Viscosity (Pa·s)')

# Format the graph
plt.xlabel('Temperature (K)', fontsize=12)
plt.ylabel('Dynamic Viscosity (Pa·s)', fontsize=12)
plt.title('Air Mixture Dynamic Viscosity vs. Temperature', fontsize=14)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
plt.tight_layout()

# Display the plot
plt.show()
