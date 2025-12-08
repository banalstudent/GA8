mport seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from PIL import Image

categories = ['Electronics', 'Clothing', 'Groceries', 'Toys', 'Books', 'Furniture']
scores = np.round(np.random.uniform(3.0, 4.9, len(categories)), 2)

data = pd.DataFrame({
    'Category': categories,
    'Satisfaction Score': scores
})

sns.set_style("whitegrid")
sns.set_context("talk")

plt.figure(figsize=(8, 8))

barplot = sns.barplot(x='Satisfaction Score', y='Category', data=data, palette='muted')

plt.title('Average Customer Satisfaction Scores by Product Category', fontsize=16)
plt.xlabel('Satisfaction Score', fontsize=12)
plt.ylabel('Product Category', fontsize=12)
plt.grid(True, axis='x', linestyle='--', alpha=0.7)

plt.savefig('chart_new5.png', dpi=64, bbox_inches='tight', pad_inches=0.05)

plt.close()

img = Image.open('chart_new5.png')
img = img.resize((512, 512))

img.save('chart.png')