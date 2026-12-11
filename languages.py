import numpy as np
import matplotlib.pyplot as plt

languages = ["French", "Spanish", "Italian", "Portuguese", "Romanian", "English", "German", "Dutch", "Danish",
              "Norwegian", "Swedish", "Polish", "Russian", "Czech", "Ukrainian", "Bulgarian"]

D = np.array([
    #  Fr    Es    It    Pt    Ro    En    De    Nl    Da    No    Sv    Pl    Ru    Cs    Uk    Bg
    [ 0.0, 29.9, 20.2, 27.1, 37.5, 46.9, 55.7, 58.2, 42.1, 43.9, 48.5, 50.5, 50.5, 57.0, 53.6, 46.9],  # French
    [29.9,  0.0, 14.0, 16.7, 30.9, 59.3, 56.8, 58.4, 51.4, 53.2, 46.5, 47.9, 52.9, 51.6, 48.6, 52.8],  # Spanish
    [20.2, 14.0,  0.0, 18.3, 27.5, 52.5, 47.6, 50.6, 48.1, 49.8, 39.0, 41.3, 43.3, 47.8, 42.5, 44.1],  # Italian
    [27.1, 16.7, 18.3,  0.0, 38.0, 56.5, 58.8, 61.2, 49.4, 51.1, 47.5, 50.0, 50.2, 56.5, 53.3, 54.9],  # Portuguese
    [37.5, 30.9, 27.5, 38.0,  0.0, 57.4, 52.6, 55.4, 54.3, 53.7, 47.2, 47.7, 50.9, 54.2, 49.8, 52.7],  # Romanian
    [46.9, 59.3, 52.5, 56.5, 57.4,  0.0, 31.3, 21.8, 24.6, 28.3, 31.0, 59.0, 52.5, 61.8, 55.2, 61.8],  # English
    [55.7, 56.8, 47.6, 58.8, 52.6, 31.3,  0.0, 13.5, 28.3, 28.1, 18.1, 53.1, 50.2, 55.9, 49.4, 50.4],  # German
    [58.2, 58.4, 50.6, 61.2, 55.4, 21.8, 13.5,  0.0, 30.1, 33.8, 20.7, 59.6, 58.0, 62.4, 55.9, 56.9],  # Dutch
    [42.1, 51.4, 48.1, 49.4, 54.3, 24.6, 28.3, 30.1,  0.0,  3.7, 10.3, 57.1, 55.3, 57.1, 57.9, 57.1],  # Danish
    [43.9, 53.2, 49.8, 51.1, 53.7, 28.3, 28.1, 33.8,  3.7,  0.0, 13.9, 55.7, 53.8, 55.7, 56.5, 55.7],  # Norwegian
    [48.5, 46.5, 39.0, 47.5, 47.2, 31.0, 18.1, 20.7, 10.3, 13.9,  0.0, 49.2, 50.7, 45.5, 50.0, 49.2],  # Swedish
    [50.5, 47.9, 41.3, 50.0, 47.7, 59.0, 53.1, 59.6, 57.1, 55.7, 49.2,  0.0,  8.4,  8.5,  7.8, 13.4],  # Polish
    [50.5, 52.9, 43.3, 50.2, 50.9, 52.5, 50.2, 58.0, 55.3, 53.8, 50.7,  8.4,  0.0, 16.9,  7.0, 15.4],  # Russian
    [57.0, 51.6, 47.8, 56.5, 54.2, 61.8, 55.9, 62.4, 57.1, 55.7, 45.5,  8.5, 16.9,  0.0, 16.3, 21.7],  # Czech
    [53.6, 48.6, 42.5, 53.3, 49.8, 55.2, 49.4, 55.9, 57.9, 56.5, 50.0,  7.8,  7.0, 16.3,  0.0, 14.8],  # Ukrainian
    [46.9, 52.8, 44.1, 54.9, 52.7, 61.8, 50.4, 56.9, 57.1, 55.7, 49.2, 13.4, 15.4, 21.7, 14.8,  0.0],  # Bulgarian
])

threshold = 42

def fiedler_vector(D):
    n = len(D)

    # adjacency matrix
    A = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i != j and D[i][j] < threshold:
                A[i][j] = 1

    # laplacian matrix
    L = -A
    for i in range(n):
        L[i][i] = sum(A[i])

    vals, vecs = np.linalg.eigh(L)
    print("lambda2 =", round(vals[1], 3))
    return vecs[:, 1]


# first clusterization
f1 = fiedler_vector(D)
cluster1 = []
rest = []
cluster_next = []
for i in range(len(languages)):
    if f1[i] >= 0:
        cluster1.append(languages[i])
    else:
        rest.append(languages[i])
        cluster_next.append(i)

print(cluster1)
print(rest)

# keep only the rows and columns that fell under cluster next group
new_D = D[cluster_next][:, cluster_next]

# cluster the second time
cluster2 = []
cluster3 = []

f2 = fiedler_vector(new_D)
for i in range(len(cluster_next)):
    if f2[i] < 0:
        cluster2.append(rest[i])
    else:
        cluster3.append(rest[i])

print('cluster 2:', cluster2)
print('cluster 3:', cluster3)

print()
print('--------------- Final result ---------------')
print('cluster 1:', cluster1)
print('cluster 2:', cluster2)
print('cluster 3:', cluster3)

indexes = []
for i in range(len(languages)):
    if languages[i] in cluster1:
        indexes.append(0)
    if languages[i] in cluster2:
            indexes.append(1)
    if languages[i] in cluster3:
            indexes.append(2)

colors = ["tab:blue", "tab:orange", "tab:green"]

for i in range(len(languages)):
    x = D[i][5]
    y = D[i][13]
    plt.scatter(x, y, s=100, color=colors[indexes[i]])
    plt.text(x + 1, y + 1, languages[i])

plt.xlabel("distance to English")
plt.ylabel("distance to Czech")
plt.title("Three clusters (threshold " + str(threshold) + ")")
plt.grid()
plt.show()