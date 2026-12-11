import os
from flask import Flask, request, redirect, render_template_string
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)
client = MongoClient(os.environ.get("MONGO_URL"))
db = client[os.environ.get("MONGO_DB", "todo_db")]
tasks = db.tasks

HTML = """
<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <title>Project 2 - Python + Nginx + MongoDB</title>
  <style>
    body { font-family: sans-serif; max-width: 700px; margin: 30px auto; }
    .info { background: #eefaf0; padding: 10px 15px; border-radius: 6px; }
    li { padding: 6px 0; }
    .done { text-decoration: line-through; color: #888; }
    input { padding: 6px; width: 60%; }
  </style>
</head>
<body>
  <h1>Danh sách công việc</h1>
  <div class="info">
    Python Flask | Proxy: <b>{{ proxy }}</b> | MongoDB: <b>{{ version }}</b>
  </div>
  <h3>Thêm công việc</h3>
  <form method="post">
    <input name="title" placeholder="Nhập công việc..." required>
    <button type="submit">Thêm</button>
  </form>
  <ul>
  {% for t in items %}
    <li>
      <span class="{{ 'done' if t.done else '' }}">{{ t.title }}</span>
      [<a href="/toggle/{{ t._id }}">{{ 'Bỏ xong' if t.done else 'Xong' }}</a>]
      [<a href="/delete/{{ t._id }}" onclick="return confirm('Xóa?')">Xóa</a>]
    </li>
  {% endfor %}
  </ul>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST" and request.form.get("title"):
        tasks.insert_one({"title": request.form["title"], "done": False})
        return redirect("/")
    return render_template_string(
        HTML,
        items=list(tasks.find()),
        version=client.server_info()["version"],
        proxy=request.headers.get("X-Proxy", "khong qua proxy"),
    )

@app.route("/toggle/<id>")
def toggle(id):
    t = tasks.find_one({"_id": ObjectId(id)})
    if t:
        tasks.update_one({"_id": t["_id"]}, {"$set": {"done": not t.get("done", False)}})
    return redirect("/")

@app.route("/delete/<id>")
def delete(id):
    tasks.delete_one({"_id": ObjectId(id)})
    return redirect("/")

@app.route("/health")
def health():
    return {"status": "ok"}
