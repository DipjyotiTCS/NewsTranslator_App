
"""
Translation service using Hugging Face M2M100 model.

This is a simple wrapper around a multilingual model.
You can swap this implementation with a cloud API (Google, DeepL, etc.)
by just changing the translate_text() function.
"""

from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch

# You can change this to another multilingual model if needed
MODEL_NAME = "facebook/m2m100_418M"

print("[translation_service] Loading translation model... This may take a while the first time.")
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

# Use GPU if available
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model.to(device)
model.eval()

# Simple mapping / validation helper (you can extend this)
SUPPORTED_LANGS = {
    "en": "en",
    "fr": "fr",
    "de": "de",
    "es": "es",
    "hi": "hi",
    "bn": "bn"
}

def normalize_lang_code(lang: str) -> str:
    lang = (lang or "").lower()
    return SUPPORTED_LANGS.get(lang, lang)

def translate_text(text: str, src_lang: str, tgt_lang: str) -> str:
    src_lang = normalize_lang_code(src_lang)
    tgt_lang = normalize_lang_code(tgt_lang)

    if not text:
        return ""

    # Configure tokenizer with the source language
    tokenizer.src_lang = src_lang

    encoded = tokenizer(text, return_tensors="pt").to(device)
    with torch.no_grad():
        generated_tokens = model.generate(
            **encoded,
            forced_bos_token_id=tokenizer.get_lang_id(tgt_lang),
            max_length=256,
            num_beams=4
        )
    translated = tokenizer.batch_decode(generated_tokens, skip_special_tokens=True)[0]
    return translated
