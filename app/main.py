from flask import Flask

app = Flask(__name__)

# Simple HTML output to verify the deployment works
HTML_CONTENT = """
<!doctype html>
<html>
  <head>
    <title>Containerized App</title>
    <meta charset="utf-8">
  </head>
  <body>
    <h1>Containerized Application Deployment on Cloud – Running Successfully</h1>
    <p>Welcome to the internship demo app. This page confirms the containerized app is live on Kubernetes.</p>
  </body>
  </html>
"""


@app.route("/")
def index():
    return HTML_CONTENT


if __name__ == "__main__":
    # Run on all interfaces so Docker can map port 5000 to the host
    app.run(host="0.0.0.0", port=5000)
