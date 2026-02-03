from flask import Flask,render_template,request

app = Flask(__name__)


# These are the routes for pages : 
@app.route("/")
def welcome():
    return "<html><H1>This is a Home Page</H2></html>"

@app.route("/index")
def index():
    return render_template('index.html')


@app.route("/about", methods=['GET' ,'POST'])
def about():
    if request.method == 'POST':
        name = request.form['name']
        return f'hello {name}'
    return render_template('about.html')

##Variable Rule

@app.route("/success/<int:score>")
def rate(score):
    if score >= 50:
        res = "PASS"
    else:
        res = "FAIL"
    return render_template('results.html', results=res)
       
if __name__ == "__main__":
    # debug=True enables auto-reload and better error messages
    app.run(debug=True)
