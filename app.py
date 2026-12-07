from flask import Flask, Response, render_template, request
import requests

app = Flask(__name__)

NGROK_URL = ""
HOP_BY_HOP_HEADERS = {
    "connection",
    "keep-alive",
    "proxy-authenticate",
    "proxy-authorization",
    "te",
    "trailers",
    "transfer-encoding",
    "upgrade",
    "host",
    "content-length",
}


@app.route("/instagram")
def insta():
    return render_template("index.html")

@app.route("/facebook")    
def face():
    return render_template("facebook.html")

@app.route("/tik_tok")    
def tiktok():
    return render_template("tik_tok.html")

    



@app.route("/<path:path>", methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"])
def proxy(path):
    target_url = f"{NGROK_URL}/{path}"
    headers = {
        k: v for k, v in request.headers.items() if k.lower() not in HOP_BY_HOP_HEADERS
    }
    headers["ngrok-skip-browser-warning"] = "true"

    resp = requests.request(
        method=request.method,
        url=target_url,
        params=request.args,
        data=request.get_data(),
        headers=headers,
        allow_redirects=False,
    )

    response_headers = [
        (k, v) for k, v in resp.headers.items() if k.lower() not in HOP_BY_HOP_HEADERS
    ]
    return Response(resp.content, status=resp.status_code, headers=response_headers)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
