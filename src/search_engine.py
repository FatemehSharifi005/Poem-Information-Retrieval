import pandas as pd
import string

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ==========================
# Load the processed dataset
# ==========================
df = pd.read_csv("processed_poems.csv")

# ==========================
# Build the TF-IDF matrix
# ==========================
vectorizer = TfidfVectorizer()

tfidf_matrix = vectorizer.fit_transform(df["processed"])

# ==========================
# Get the user's search query
# ==========================
query = input("Enter your query: ")

query_vector = vectorizer.transform([query])

# ==========================
# Compute cosine similarity
# ==========================
similarities = cosine_similarity(query_vector, tfidf_matrix).flatten()

print("Max similarity:", similarities.max())
print("Top 10 similarities:")
print(sorted(similarities, reverse=True)[:10])

# Sort poems by similarity score (highest first)
top_indices = similarities.argsort()[::-1]

rank = 1

for idx in top_indices:

    # Skip results with very low similarity
    if similarities[idx] < 0.0001:
        continue

    print(f"\nRank {rank}")
    print(f"Title : {df.loc[idx, 'title']}")
    print(f"Author: {df.loc[idx, 'author']}")
    print(f"Score : {similarities[idx]:.4f}")

    # Display a preview of the poem
    print("\nPoem Preview:")
    print(df.loc[idx, 'poem'][:400])

    print("\n" + "=" * 70)

    rank += 1

    # Show only the top 5 results
    if rank > 5:
        break

# Handle the case where no relevant poem is found
if rank == 1:
    print("No relevant poems found.")
