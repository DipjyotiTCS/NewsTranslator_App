
# Flask Translator with COMET Evaluation

This is a minimal, ready-to-run Flask application that:
- Translates text between languages using a Hugging Face multilingual model (M2M100).
- Evaluates the translation quality using COMET.
- Provides a simple web UI and a REST endpoint.

## 1. Setup

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

pip install --upgrade pip
pip install -r requirements.txt
```

> Note: The first run will download the translation model and COMET models,
> which can take some time and disk space.

## 2. Run the Flask app

```bash
python app.py
```

Open your browser at: http://localhost:5000

- Enter text, source language code (e.g. `en`), and target language code (e.g. `fr`).
- Optionally provide a reference translation.
- Click **Translate** to see the translation and COMET score.

## 3. Compute a baseline COMET score

Edit the small test set inside `baseline_eval.py` to match your use-case,
then run:

```bash
python baseline_eval.py
```

It will:
- Translate the test sentences.
- Score each with COMET.
- Print and average them as a **baseline** for your current configuration.

## 4. Customization

- To use a different translation model, change `MODEL_NAME` in `services/translation_service.py`.
- To use cloud APIs (e.g., Google/DeepL), replace the `translate_text()` function with API calls.
- Extend `SUPPORTED_LANGS` or just pass language codes supported by the model (e.g. `en`, `fr`, `hi`, `bn`, ...).

## 5. Deployment

For production:
- Use a proper WSGI server like `gunicorn` or `uwsgi` in front of this app.
- Put a reverse proxy like Nginx in front.
- Make sure to preload models at startup and configure enough RAM/CPU/GPU.
