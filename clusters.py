import torch
from sentence_transformers import SentenceTransformer
from sklearn.cluster import KMeans

questions=[
    "Do you like socialising and meeting with new peopls",
    "Do you like attending parties on frequent basis? ",
    "Do u enjoy problem solving and puzzles?",
    "Are u interested in the maths heavy courses?",
    "Do u get distracted easily while working?",
    "Do u have trouble focusing on a particular task?"
]
model = SentenceTransformer('all-MiniLM-L6-v2')
embeddings=model.encode(questions)


num_clusters = 3
kmeans = KMeans(n_clusters=num_clusters, random_state=42)
labels = kmeans.fit_predict(embeddings)


clusters = {}
for i, label in enumerate(labels):
    clusters.setdefault(label, []).append(questions[i])


for cluster_id, qs in clusters.items():
    print(f"\nCluster {cluster_id}:")
    for q in qs:
        print(f" - {q}")