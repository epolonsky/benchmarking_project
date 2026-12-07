import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

#write out the tool names in order
tools = ['OrthoFinder', 'Proteinortho', 'SonicParanoid2', 'OrthoLoger']

#put the values of Jaccard similarities (%) from the previously calculated table
jaccard_matrix = np.array([
    [100.00, 33.21, 41.04, 33.32],  #OrthoFinder
    [33.21, 100.00, 35.65, 32.93],  #Proteinortho
    [41.04, 35.65, 100.00, 36.56],  #SonicParanoid2
    [33.32, 32.93, 36.56, 100.00],  #OrthoLoger
])

#plot the heatmap
plt.figure(figsize=(6, 5))
sns.heatmap(
    jaccard_matrix,
    annot=True,
    fmt='.2f',
    cmap='Blues',
    vmin=30,
    vmax=45,  #make the color contrast be in the 32%–41% range
    xticklabels=tools,
    yticklabels=tools,
    cbar_kws={'label': 'Jaccard Similarity (%)'},
)

plt.title('Pairwise Jaccard Similarity Across Orthology Tools')
#create title for heatmap 
plt.tight_layout()
plt.savefig('jaccard_heatmap.png', dpi=300)
#saving the figure under the name jaccard_heatmap.png
plt.show()
#displays the newly created heatmap
