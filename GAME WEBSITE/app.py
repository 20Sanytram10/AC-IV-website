from flask import Flask, render_template, session

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html", active="home")

@app.route("/about")
def about():
    return render_template("about.html", active="about")

@app.route("/gameplay")
def gameplay():
    return render_template("gameplay.html", active="gameplay")

@app.route("/history")
def history():
    return render_template("history.html", active="history")

@app.route("/tips")
def tips():
    return render_template("tips.html", active="tips")




if __name__ == "__main__":
    app.run(debug=True)