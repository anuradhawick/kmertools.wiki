import numpy as np
import pandas as pd
import seaborn as sns

import matplotlib.pyplot as plt

# Get read labels
with open("examples/cov/reads_R1.fastq", "r") as myfile:
    read_labels = ["_".join(line.strip().split()[0][1:].split("_")[:-2]) for i, line in enumerate(myfile) if i % 4 == 0]

# Read vectors
with open("examples/cov/kmer_cov_reads/kmers.vectors", "r") as myfile:
    data = myfile.read()

data = data.strip().split('\n')
data = [list(map(float, row.split(','))) for row in data]
np_array = np.array(data)

# Define custom headers
headers = [f"bin_{i+1}" for i in range(20)]

# Convert the numpy array to a pandas DataFrame with custom headers
df = pd.DataFrame(np_array, columns=headers)

# Adding the new column
df['Label'] = read_labels

# Melt the filtered DataFrame for better plotting with seaborn
df_melted = df.melt(id_vars='Label', var_name='Feature', value_name='Value')

# Create boxen plot
plt.figure(figsize=(15, 6))
sns.boxenplot(data=df_melted, x="Feature", y="Value", hue="Label")
plt.title("Boxen plot for k-mer coverage histograms")
plt.xlabel("Bins")
plt.ylabel("Normalised frequency")
plt.savefig("examples/cov/kmer_cov_hist.png", dpi=150, format="png", bbox_inches='tight')
plt.show()