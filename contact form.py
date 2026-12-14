
from flask import Flask, request, render_template_string

app = Flask(__name__)
data = []

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        data.append([request.form["name"], request.form["email"],
                     request.form["message"]])

    return render_template_string("""
    <html>
    <head><title>Contact Form</title>
    <style>
    body {background:#eee; font-family:Arial; margin:0; padding:30px 15px;}
    .box {background:white; padding:30px; width:450px;
    max-width:100%; box-sizing:border-box; margin:auto;
    border-radius:10px; box-shadow:0 2px 8px #bbb;}
    h2 {color:#555; text-align:center;}
    input, textarea {width:100%; padding:12px; margin:10px 0;
    box-sizing:border-box; border:1px solid #ccc; border-radius:5px;}
    textarea {height:90px; resize:vertical;}
    button {width:100%; padding:12px; background:#666;
    color:white; border:0; border-radius:5px; cursor:pointer;}
    .entry {background:#f5f5f5; padding:12px; margin:12px 0;
    border-radius:5px; overflow-wrap:anywhere;}
    </style></head>
    <body>
    <div class="box">
    <h2>Contact Form</h2>
    <form method="POST">
    Name: <input name="name" required>
    Email: <input type="email" name="email" required>
    Message: <textarea name="message" required></textarea>
    <button type="submit">Submit</button>
    </form>
    <h2>Submitted Information</h2>
    {% for row in data %}
    <div class="entry">
    <b>Name:</b> {{row[0]}}<br><br>
    <b>Email:</b> {{row[1]}}<br><br>
    <b>Message:</b> {{row[2]}}
    </div>
    {% endfor %}
    </div></body></html>
    """, data=data)

if __name__ == "__main__":
    app.run(debug=True)
