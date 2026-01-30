from pathlib import Path

from flask import Flask, render_template, request

from spam_detector import load_default_detector


PROJECT_DIR = Path(__file__).resolve().parent

app = Flask(
    __name__,
    static_folder=str(PROJECT_DIR / "static"),
    template_folder=str(PROJECT_DIR / "templates"),
)


_detector = None


def _get_detector():
    global _detector
    if _detector is None:
        _detector = load_default_detector(PROJECT_DIR)
    return _detector


@app.get("/")
def index():
    return render_template("index.html", result=None, text="")


@app.post("/predict")
def predict():
    text = request.form.get("text", "")
    result = _get_detector().predict(text)
    return render_template(
        "index.html",
        result={"label": result.label, "confidence": result.confidence},
        text=text,
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=True)
