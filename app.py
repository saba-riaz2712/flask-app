from flask import Flask, render_template

app = Flask(_name_)

@app.route("/")
def index():
    return "Hello from Flask!"

if _name_ == "_main_":
    app.run(debug=True)