from flask import Flask, jsonify

#creating an instance of the Flask class
app = Flask(__name__)

#defining a route for the root URL
@app.route("/")
def hello_world():
    return {"message": "Hello, World!"}