
from flask import Flask, render_template, request, jsonify
from services.translation_service import translate_text
from services.comet_service import score_translation

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/api/translate", methods=["POST"])
def api_translate():
    data = request.get_json(force=True)
    src_text = data.get("text", "").strip()
    src_lang = data.get("src_lang", "en").strip()
    tgt_lang = data.get("tgt_lang", "fr").strip()
    reference = data.get("reference")  # optional

    if not src_text:
        return jsonify({"error": "Text is required"}), 400

    translation = translate_text(src_text, src_lang, tgt_lang)
    comet_score = score_translation(src_text, translation, reference)

    return jsonify({
        "translation": translation,
        "comet_score": comet_score,
        "src_lang": src_lang,
        "tgt_lang": tgt_lang
    })

if __name__ == "__main__":
    # For local development
    app.run(host="0.0.0.0", port=5000, debug=True)
