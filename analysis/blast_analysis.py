import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/blast_results.tsv", sep='\t')

#review済みか
print(df["DB"].value_counts())

#上位10件の表示
print(df.head(10).to_string(index=False))

#代表値
for col in ["Identities(%)", "Positives(%)", "Score(Bits)", "E()"]:
    #print(f"{col}の平均値: {df[col].mean():.2f}")
    #print(f"{col}の中央値: {df[col].median():.2f}")
    #print(f"{col}の最小値: {df[col].min():.2f}")
    #print(f"{col}の最大値: {df[col].max():.2f}")
    #print()
    print(df[col].describe())

#図示
#for col in ["Identities(%)", "Positives(%)", "Score(Bits)", "E()"]:
    #df[col].hist(bins=20)
    #plt.xlabel(col)
    #plt.ylabel("Number of hits")
    #plt.savefig(f"{col}_hist.png", dpi=150)
    #plt.clf()

# 生物種
print("種の数:", df["Organism"].nunique())
print(df["Organism"].value_counts().head(10))