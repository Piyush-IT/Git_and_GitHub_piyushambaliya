import json
import os

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from pymongo import MongoClient

load_dotenv()

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

client = MongoClient(os.getenv("MONGO_URI", "mongodb://localhost:27017/"))
collection = client["todo_db"]["items"]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/todo")
def todo():
    return render_template("todo.html")



@app.route("/api")
def api():
    with open(os.path.join(BASE_DIR, "data.json")) as file:
        data = json.load(file)
    return jsonify(data)


@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():
    data = request.get_json(silent=True) or request.form
    item_name = data.get("itemName")
    item_description = data.get("itemDescription")

    if not item_name or not item_description:
        return jsonify({"error": "itemName and itemDescription are required"}), 400

    collection.insert_one(
        {"itemName": item_name, "itemDescription": item_description}
    )
    return jsonify({"message": "To-Do item saved successfully"}), 201


if __name__ == "__main__":
    app.run(debug=True)
