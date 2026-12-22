import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#[0]=date [1]=wind [2]=temp [3]=tempMin [4]=tempMax [5]=sunH [6]=TD [7]=Someting
# data = np.genfromtxt('dataset1.csv', delimiter=';', usecols=[1,2,3,4,5,6,7], converters={5: lambda s: 0 if s == b"-1" else float(s), 7: lambda s: 0 if s == b"-1" else float(s)})
# dates = np.genfromtxt('dataset1.csv', delimiter=';', usecols=[0])

# labels = []
# for label in dates:
#   if label < 20000301:
#     labels.append('winter')
#   elif 20000301 <= label < 20000601:
#     labels.append('lente')
#   elif 20000601 <= label < 20000901:
#     labels.append('zomer')
#   elif 20000901 <= label < 20001201:
#     labels.append('herfst')
#   else: # from 01-12 to end of year
#     labels.append('winter')


# Load the CSV file
file_path = 'dataset/dataset1.csv'
data = pd.read_csv(file_path, delimiter=';')

# Extract numerical data (excluding the first column)
X = data.iloc[:, 2:].values

# Standardize the data
X_scaled = (X - np.mean(X, axis=0)) / np.std(X, axis=0)

# K-means implementation
def kmeans(X, n_clusters, max_iter=100):
    # Initialize centroids randomly
    centroids = X[np.random.choice(X.shape[0], n_clusters, replace=False)]

    for _ in range(max_iter):
        # Assign each point to the nearest centroid
        distances = np.linalg.norm(X[:, np.newaxis] - centroids, axis=2)
        labels = np.argmin(distances, axis=1)

        # Update centroids
        new_centroids = np.array([X[labels == k].mean(axis=0) for k in range(n_clusters)])

        # Check for convergence
        if np.all(centroids == new_centroids):
            break

        centroids = new_centroids

    return labels, centroids

# Apply K-means clustering
n_clusters = 4
labels, centroids = kmeans(X_scaled, n_clusters)

# Add cluster labels to the original data
data['Cluster'] = labels

# Plot the clusters
plt.figure(figsize=(10, 6))
plt.scatter(data.iloc[:, 0], data.iloc[:, 2], c=data['Cluster'], cmap='viridis')
plt.xlabel(data.columns[0])
plt.ylabel(data.columns[2])
plt.title('K-means Clustering (Manual Implementation)')
# plt.colorbar(label='Cluster')
plt.show()