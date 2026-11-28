from flask import Flask, request, jsonify, send_from_directory
import base64, os, time

app = Flask(__name__)
os.makedirs("shots", exist_ok=True)

@app.route("/")
def index():
    return send_from_directory(".", "index.html")

@app.route("/upload", methods=["POST"])
def upload():
    data = request.get_json(force=True)
    img = data.get("img", "").split(",")[-1]
    if not img:
        return jsonify(ok=False), 400

    ip = (request.headers.get("CF-Connecting-IP")
          or request.headers.get("X-Forwarded-For")
          or request.remote_addr)
    ua = request.headers.get("User-Agent", "")
    fn = f"shots/{int(time.time()*1000)}_{ip}.jpg"

    with open(fn, "wb") as f:
        f.write(base64.b64decode(img))
    with open("shots/log.txt", "a", encoding="utf-8") as f:
        f.write(f"{fn} | {ip} | {ua}\n")

    print(f"[+] {fn}  {ip}")
    return jsonify(ok=True)

if __name__ == "__main__":
    app.run("0.0.0.0", 8080)
