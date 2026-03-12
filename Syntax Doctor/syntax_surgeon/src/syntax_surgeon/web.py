"""Simple Flask web interface for Syntax Surgeon."""

from flask import Flask, render_template, request
from . import ast_checker, formatter

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    code = ""
    if request.method == "POST":
        code = request.form.get("code", "")
        if ast_checker.is_valid(code):
            result = formatter.format_code(code)
        else:
            error = "Syntax error detected"
    return render_template("index.html", code=code, result=result, error=error)


if __name__ == "__main__":
    app.run(debug=True)
