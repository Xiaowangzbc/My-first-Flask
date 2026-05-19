from flask import Flask,render_template,request

app = Flask(__name__)

@app.route('/',methods=["GET","POST"])
def home():
    if request.method == 'POST':
        msg= request.form.get("msg")
        return f"你输入的是：{msg}"
    return render_template("index.html")
app.run(debug=True)