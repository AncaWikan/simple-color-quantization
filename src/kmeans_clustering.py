import numpy as np


def initialize_centroids(pixels, k):
    indices = np.random.choice(len(pixels), size=k, replace=False)
    return pixels[indices].astype(np.float64)


def assign_pixels_to_clusters(pixels, centroids):
    distances = np.sqrt(np.sum((pixels[:, np.newaxis, :] - centroids[np.newaxis, :, :]) ** 2, axis=2))
    return np.argmin(distances, axis=1)


def update_centroids(pixels, labels, k):
    new_centroids = np.zeros((k, 3), dtype=np.float64)
    for i in range(k):
        cluster_pixels = pixels[labels == i]
        if len(cluster_pixels) > 0:
            new_centroids[i] = cluster_pixels.mean(axis=0)
        else:
            new_centroids[i] = pixels[np.random.randint(0, len(pixels))]
    return new_centroids


def kmeans(pixels, k, max_iterations=100, tolerance=1e-4):
    pixels = pixels.astype(np.float64)
    centroids = initialize_centroids(pixels, k)

    for iteration in range(max_iterations):
        labels = assign_pixels_to_clusters(pixels, centroids)
        new_centroids = update_centroids(pixels, labels, k)
        centroid_shift = np.sqrt(np.sum((new_centroids - centroids) ** 2, axis=1)).max()
        centroids = new_centroids

        if centroid_shift < tolerance:
            print(f"  K-Means konvergen pada iterasi {iteration + 1}")
            break
    else:
        print(f"  K-Means mencapai iterasi maksimal ({max_iterations})")

    return labels, centroids


def quantize_pixels(pixels, labels, centroids):
    quantized = centroids[labels]
    return np.clip(quantized, 0, 255).astype(np.uint8)
