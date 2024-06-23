import matplotlib.pyplot as plt
import pandas as pd

df_ef = pd.read_csv("examples/oligo/NZ_CP050491.1.csv")
df_pa = pd.read_csv("examples/oligo/CP007224.1.csv")

trimers = list(df_ef.columns)

plt.figure(figsize=(10,3))

plt.plot(trimers, df_ef.loc[0, :].values.tolist(), linewidth=1, color="blue", label="Enterococcus faecalis strain EGM183")
plt.plot(trimers, df_pa.loc[0, :].values.tolist(), linewidth=1, color="red", label="Pseudomonas aeruginosa PA96")

plt.title('Normalised 3-mer count comparison of NZ_CP050491.1 and CP007224.1')
plt.ylabel('Normalised 3-mer counts')
plt.xlabel('3-mers')
plt.xticks(rotation=60)
plt.legend()

plt.savefig("examples/oligo/NZ_CP050491.1_CP007224.1_kmer_comp.png", dpi=150, format="png", bbox_inches='tight')
plt.show()