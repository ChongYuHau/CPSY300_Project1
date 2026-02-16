import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv('All_Diets.csv')

df.fillna(df.mean, inplace=True)

# find average macros of each diet type
avg_macros = df.groupby('Diet_type')[['Protein(g)', 'Carbs(g)', 'Fat(g)']].mean()
print(avg_macros)

# find top 5 protein recipies
top_protein = df.sort_values(["Diet_type", "Protein(g)"], ascending=[True, False]).groupby('Diet_type').head(5)
print(top_protein)

# create new mtrics by finding the the protien to carb and carb to fat ratio fro all recipies
df['Protein_to_Carb_ratio'] = df['Protein(g)'] / df['Carbs(g)']
df['Carbs_to_Fat_ratio'] = df['Carbs(g)'] / df['Fat(g)']

print(df['Protein_to_Carb_ratio'])
print(df['Carbs_to_Fat_ratio'])

# common cuisines in relation to diet type
# result = pd.crosstab(df.Cuisine_type, df.Diet_type)
# average = result.div(result.sum(1).array, axis=0).mul(100).round(2).add_suffix('_Avg')
# pd.concat((result, average), axis=1)

# displays barplot of average macros for each diet type
sns.barplot(x=avg_macros.index, y=avg_macros['Protein(g)'])
plt.title('Average Protien by Diet Type')
plt.ylabel('Average Protein(g)')
plt.show()

# heatmap of average macros for each diet type
sns.heatmap(data=avg_macros)
plt.title('Average macro-nutrients by Diet Type')
plt.ylabel('Average Macro-Nutrients')
plt.show()

sns.scatterplot(data=top_protein, x='Protein(g)', y='Cuisine_type')
plt.title('Top Protein Recipes Relation to Cuisine Type')
plt.show()