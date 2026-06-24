import json

def load_candidates(jsonl_path):
    candidates = []

    with open(jsonl_path, "r", encoding="utf-8") as f:
        for line in f:
            candidates.append(json.loads(line))

    return candidates