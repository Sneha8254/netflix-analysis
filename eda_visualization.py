import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('netflix_titles.csv')
sns.set_theme(style="whitegrid")

plt.figure(figsize=(8, 5))
df['type'].value_counts().plot.pie(
    autopct='%1.1f%%', 
    startangle=90, 
    colors=['#E50914', '#221F1F'], 
    textprops={'color':"white", 'weight':'bold'}
)

plt.title('Netflix Content Type Distribution (Movies vs TV Shows)', fontsize=14, pad=20)
plt.ylabel('')
plt.savefig('netflix_content_distribution.png', bbox_inches='tight', dpi=300)
print("\n--- Visualization Created successfully! ---")
print("Saved the chart as 'netflix_content_distribution.png'\n")
