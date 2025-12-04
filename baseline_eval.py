
"""
Simple baseline evaluation script.

Run with:
    python baseline_eval.py

It will translate a small test set and print the average COMET score.
"""

from services.translation_service import translate_text
from services.comet_service import score_translation

# You should expand this list with realistic examples for your use case.
TEST_SET = [
    {
        "src": "How are you today?",
        "ref": "Comment allez-vous aujourd'hui ?"
    },
    {
        "src": "This is a test sentence.",
        "ref": "Ceci est une phrase de test."
    },
    {
        "src": "The weather is nice and sunny.",
        "ref": "Il fait beau et ensoleillé."
    }
]

def compute_baseline(src_lang="en", tgt_lang="fr") -> float:
    scores = []
    for item in TEST_SET:
        src = item["src"]
        ref = item.get("ref")
        mt = translate_text(src, src_lang, tgt_lang)
        score = score_translation(src, mt, ref)
        print(f"SRC: {src}")
        print(f"MT : {mt}")
        print(f"REF: {ref}")
        print(f"COMET: {score:.4f}")
        print("-" * 40)
        scores.append(score)
    baseline = sum(scores) / len(scores) if scores else 0.0
    return baseline

if __name__ == "__main__":
    baseline_score = compute_baseline()
    print(f"Baseline COMET score: {baseline_score:.4f}")
