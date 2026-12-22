import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#[0]=date [1]=wind [2]=temp [3]=tempMin [4]=tempMax [5]=sunH [6]=TD [7]=Someting
# Laad data
data = np.genfromtxt('dataset/dataset1.csv', delimiter=';', usecols=[0, 2],
                     converters={5: lambda s: 0 if s == b"-1" else float(s),
                                 7: lambda s: 0 if s == b"-1" else float(s)})

# Normaliseer de data
def normalize(data):
    min_vals = np.min(data, axis=0)
    max_vals = np.max(data, axis=0)
    return (data - min_vals) / (max_vals - min_vals)

data_normalized = normalize(data)

# K-means clustering
def kmeans(data, k, max_iterations=300):
    # Initialiseer centroiden
    centroids = data[np.random.choice(data.shape[0], k, replace=False)]

    for _ in range(max_iterations):
        # Wijs elk datapunt toe aan het dichtstbijzijnde centroid
        distances = np.linalg.norm(data[:, np.newaxis] - centroids, axis=2)
        labels = np.argmin(distances, axis=1)

        # Werk de centraiden bij
        new_centroids = np.array([data[labels == i].mean(axis=0) for i in range(k)])

        # Controleer op overlapping
        if np.all(centroids == new_centroids):
            break

        centroids = new_centroids

    return labels, centroids

# Bereken inertia (som van kwadraten van afstanden tot dichtstbijzijnde centroid)
def calculate_inertia(data, labels, centroids):
    inertia = 0
    for i in range(len(data)):
        inertia += np.linalg.norm(data[i] - centroids[labels[i]]) ** 2
    return inertia

# Bepaal het optimale aantal clusters met behulp van de elbow-methode
inertias = []
k_values = range(1, 11)

for k in k_values:
    labels, centroids = kmeans(data_normalized, k)
    inertias.append(calculate_inertia(data_normalized, labels, centroids))


plt.plot(k_values, inertias, 'bo-')
plt.xlabel('Number of clusters (k)')
plt.ylabel('Inertia')
plt.title('Scree Plot for Optimal k')
plt.xticks(np.arange(1, 11, 1))
plt.show()

# bepaal de optimale K
# deze waarde moet bepaald worden op basis van de plot
optimal_k = 4
print(f"The optimal number of clusters is: {optimal_k}")

# Voer K-means clustering uit met de optimale k
labels, centroids = kmeans(data_normalized, optimal_k)

# Visualiseer de clusters
plt.scatter(data_normalized[:, 0], data_normalized[:, 1], c=labels, cmap='rainbow')
plt.scatter(centroids[:, 0], centroids[:, 1], s=300, c='black', marker='X')
plt.xlabel("Date (normalized)")
plt.ylabel("Temperature (normalized)")
plt.title('K-means Clustering')
plt.show()
