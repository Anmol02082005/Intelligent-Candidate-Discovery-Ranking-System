import os
import numpy as np
import pandas as pd
from src.extractors.jd_to_search_text import (
    build_jd_search_text
)
from src.scoring.behavior_scorer import (
    behavior_score
)
from src.scoring.role_fit import (
    role_fit_score
)
from src.scoring.explanation_generator import (
    generate_explanation
)
from src.loaders.data_loader import load_candidates
from src.parsers.jd_parser import extract_jd_text
from src.extractors.jd_understanding import extract_requirements

from src.embeddings.document_builder import (
    build_candidate_document
)
from src.embeddings.embedder import (
    create_embeddings
)
from src.embeddings.faiss_index import (
    build_faiss_index,
    search_candidates
)

from src.scoring.hybrid_scorer import (
    calculate_final_score
)


# ======================================
# 1. Load Candidates
# ======================================
print("Loading candidates...")

candidates = load_candidates(
    "data/raw/candidates.jsonl"
)

print(f"Loaded {len(candidates)} candidates")


# ======================================
# 2. Build Candidate Documents
# ======================================
print("Building candidate documents...")

documents = []

# Use first 1000 for testing
for candidate in candidates:
    document = build_candidate_document(
        candidate
    )
    documents.append(document)

print(f"Built {len(documents)} documents")


# ======================================
# 3. Create Candidate Embeddings
# ======================================
# ======================================
# 3. Create / Load Embeddings
# ======================================

embedding_path = (
    "data/processed/candidate_embeddings.npy"
)

if os.path.exists(embedding_path):
    print("Loading saved embeddings...")

    candidate_embeddings = np.load(
        embedding_path
    )

else:
    print("Creating embeddings...")

    candidate_embeddings = create_embeddings(
        documents
    )

    np.save(
        embedding_path,
        candidate_embeddings
    )

    print(
        f"Embeddings saved to "
        f"{embedding_path}"
    )

print(
    "Embedding Shape:",
    candidate_embeddings.shape
)


# ======================================
# 4. Build FAISS Index
# ======================================
print("Building FAISS index...")

index = build_faiss_index(
    candidate_embeddings
)

print("FAISS index ready.")


# ======================================
# 5. Read Job Description
# ======================================
print("Reading job description...")

jd_text = extract_jd_text(
    "data/raw/job_description.docx"
)


# ======================================
# 6. Extract JD Requirements
# ======================================
requirements = extract_requirements(
    jd_text
)

print("\nJD Requirements:")
print(requirements)


# ======================================
# 7. Create JD Embedding
# ======================================
print("\nEmbedding JD...")

search_text = build_jd_search_text(
    jd_text,
    requirements
)
print("\nJD Search Text:")
print(search_text)

jd_embedding = create_embeddings(
    [search_text]
)


# ======================================
# 8. Semantic Search
# ======================================
print("Searching candidates...")

scores, indices = search_candidates(
    index,
    jd_embedding,
    top_k=500
)


# ======================================
# 9. Hybrid Re-ranking
# ======================================
print("Re-ranking candidates...")

results = []

for semantic_score, idx in zip(
    scores[0],
    indices[0]
):
    candidate = candidates[idx]

    semantic = float(semantic_score)

    hybrid = calculate_final_score(
        semantic,
        candidate,
        requirements
    )

    behavior = behavior_score(
        candidate
    )

    role = role_fit_score(
        candidate
    )

    final_score = (
        hybrid * 0.60 +
        behavior * 0.20 +
        role * 0.20
    )

    results.append({
    "candidate_id":
        candidate["candidate_id"],

    "title":
        candidate["profile"].get(
            "current_title",
            "Unknown"
        ),

    "experience":
        candidate["profile"].get(
            "years_of_experience",
            0
        ),

    "score":
        final_score,

    "explanation":
        generate_explanation(
            candidate,
            requirements
        )
})

# ======================================
# 10. Sort Results
# ======================================
results.sort(
    key=lambda x: x["score"],
    reverse=True
)


# ======================================
# 11. Print Top 10
# ======================================
print("\nTop Ranked Candidates:\n")

for rank, row in enumerate(
    results[:10],
    start=1
):
    print(
        f"{rank}. "
        f"{row['candidate_id']} | "
        f"{row['title']} | "
        f"{row['experience']} yrs | "
        f"Score = {row['score']:.4f}"
    )


# ======================================
# 12. Save Submission CSV
# ======================================
submission = []

for rank, row in enumerate(
    results,
    start=1
):
   submission.append({
    "rank": rank,
    "candidate_id":
        row["candidate_id"],
    "score":
        round(row["score"], 4),
    "explanation":
        row["explanation"]
})

df = pd.DataFrame(
    submission
)

output_path = (
    "data/outputs/submission.csv"
)

df.to_csv(
    output_path,
    index=False
)

print(
    f"\nSubmission saved at:\n{output_path}"
)


embedding_path = "data/processed/candidate_embeddings.npy"

if os.path.exists(embedding_path):
    print("Loading saved embeddings...")
    candidate_embeddings = np.load(embedding_path)

else:
    print("Creating embeddings...")
    candidate_embeddings = create_embeddings(
        documents
    )
    np.save(
        embedding_path,
        candidate_embeddings
    )