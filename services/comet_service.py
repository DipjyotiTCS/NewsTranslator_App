"""
COMET-based evaluation service (reference-based only).

We use:
  - Unbabel/wmt22-comet-da: a reference-based COMET model.

COMET will:
  - Take (src, mt, ref)
  - Return a score in [0, 1] where 1 ~ perfect translation.
"""

from comet import download_model, load_from_checkpoint

print("[comet_service] Loading COMET model... This may take a while the first time.")

# Reference-based Direct Assessment model (main COMET v2 model)
MODEL_PATH = download_model("Unbabel/wmt22-comet-da")
comet_model = load_from_checkpoint(MODEL_PATH)


def score_translation(src: str, mt: str, ref: str | None = None) -> float:
    """
    Returns a COMET score for a single translation.

    - Requires a reference translation (ref).
    - If no reference is provided, returns 0.0 for now.
    """
    if not mt:
        return 0.0

    if not ref:
        # No reference: we can't compute a proper COMET score with this model.
        # You can change this behavior (e.g., return None) if you prefer.
        return 0.0

    data = [{"src": src, "mt": mt, "ref": ref}]
    # gpus=0 means CPU-only; set gpus=1 if you have a GPU and COMET is configured for it.
    model_output = comet_model.predict(data, batch_size=8, gpus=0)

    # COMET 2.x returns an object with .system_score
    return float(model_output.system_score)
