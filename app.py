import os
from flask import Flask

app = Flask(__name__)
VERSION = "v2"

@app.route("/")
def home():
    commit = os.environ.get("RENDER_GIT_COMMIT", "local")[:7]
    return f"""
    <html><head><meta charset="UTF-8"><title>CI/CD Python</title></head>
    <body style="font-family:sans-serif;text-align:center;margin-top:80px">
      <h1>Python Flask - CI/CD voi GitHub Actions + Render</h1>
      <p>Sinh vien: Truong Hoang Dang Khoa - DH52300896 - D23_TH06</p>
      <h2>Phien ban: {VERSION}</h2>
      <p>Commit: {commit}</p>
    </body></html>
    """

@app.route("/health")
def health():
    return {"status": "ok", "version": VERSION}
