import re

AI_SKILLS = [
    "Python",
    "Embeddings",
    "LLM",
    "Fine-tuning",
    "FAISS",
    "Milvus",
    "Pinecone",
    "Qdrant",
    "Elasticsearch",
    "OpenSearch",
    "Sentence Transformers",
    "RAG",
    "NLP",
    "Retrieval",
    "Ranking",
    "Recommendation Systems",
    "XGBoost",
    "LoRA",
    "QLoRA",
    "PEFT",
    "A/B Testing"
]


def extract_requirements(jd_text):
    skills = []

    text_lower = jd_text.lower()

    for skill in AI_SKILLS:
        if skill.lower() in text_lower:
            skills.append(skill)

    experience = None

    match = re.search(
        r'(\d+)\s*[–-]\s*(\d+)\s*years',
        jd_text
    )

    if match:
        experience = {
            "min": int(match.group(1)),
            "max": int(match.group(2))
        }

    return {
        "required_skills": skills,
        "experience": experience
    }