from flask import Flask

app = Flask(__name__)



# These are the routes for pages : 

@app.route("/")
def welcome():
    return "This is a Home Page"

@app.route("/index")
def index():
    return "This is a Index Page"


if __name__ == "__main__":
    # debug=True enables auto-reload and better error messages
    app.run(debug=True)
