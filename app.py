from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from database import init_db, save_chat

app = Flask(__name__)
app.secret_key = "chatbot_kampus_secret"

# inisialisasi database
init_db()

# =========================
# LOGIN USER (dummy data)
# =========================
users = {
    "mahasiswa": "123",
    "admin": "admin123"
}

# =========================
# LOAD DATASET CHATBOT
# =========================
with open('dataset.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

questions = [item["pertanyaan"] for item in data]
answers = [item["jawaban"] for item in data]

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(questions)

# =========================
# AI RESPONSE FUNCTION
# =========================
def get_response(user_input):
    user_vec = vectorizer.transform([user_input])
    similarity = cosine_similarity(user_vec, X)

    index = similarity.argmax()
    score = similarity[0][index]

    if score < 0.3:
        return "Maaf, saya belum memahami pertanyaan itu."

    return answers[index]

# =========================
# LOGIN ROUTE
# =========================
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username in users and users[username] == password:
            session["user"] = username
            return redirect(url_for("home"))

        return "Login gagal! username atau password salah"

    return render_template("login.html")

# =========================
# LOGOUT ROUTE
# =========================
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))

# =========================
# HOME (CHAT PAGE)
# =========================
@app.route("/")
def home():
    if "user" not in session:
        return redirect(url_for("login"))

    return render_template("index.html", user=session["user"])

# =========================
# CHAT API
# =========================
@app.route("/chat", methods=["POST"])
def chat():
    if "user" not in session:
        return jsonify({"response": "Silakan login dulu!"})

    user_input = request.json["message"]
    response = get_response(user_input)

    # simpan ke database
    save_chat(user_input, response)

    return jsonify({"response": response})

# =========================
# RUN APP
# =========================
if __name__ == "__main__":
    app.run(debug=True)