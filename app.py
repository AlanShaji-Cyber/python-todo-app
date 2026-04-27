from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)
tasks = []

html = """
<!DOCTYPE html>
<html>
<head>
<title>Todo</title>
<style>
body {
    background:#0d0d0d;
    color:white;
    font-family: Arial;
    text-align:center;
}

.container {
    width: 400px;
    margin: 50px auto;
}

h1 { color:#aaff00; }

input {
    padding:10px;
    width:70%;
    border:none;
    border-radius:5px;
}

button {
    padding:10px;
    background:#aaff00;
    border:none;
    border-radius:5px;
}

.task {
    background:#1a1a1a;
    margin:10px;
    padding:10px;
    border-radius:8px;
    display:flex;
    justify-content:space-between;
}

.done {
    text-decoration: line-through;
    color: gray;
}

a {
    margin-left:10px;
    text-decoration:none;
}

.done-btn { color:lime; }
.delete-btn { color:red; }
</style>
</head>

<body>

<div class="container">
<h1>// todo</h1>

<form method="POST">
<input name="task" placeholder="What needs to be done?" required>
<button>Add</button>
</form>

{% for t in tasks %}
<div class="task">
<span class="{{'done' if t['done'] else ''}}">
{{t['text']}}
</span>

<div>
<a class="done-btn" href="/done/{{loop.index0}}">✔</a>
<a class="delete-btn" href="/delete/{{loop.index0}}">Delete</a>
</div>
</div>
{% endfor %}

</div>

</body>
</html>
"""

@app.route("/", methods=["GET","POST"])
def home():
    if request.method == "POST":
        tasks.append({"text": request.form["task"], "done": False})
    return render_template_string(html, tasks=tasks)

@app.route("/delete/<int:id>")
def delete(id):
    tasks.pop(id)
    return redirect("/")

@app.route("/done/<int:id>")
def done(id):
    tasks[id]["done"] = True
    return redirect("/")

app.run(host="0.0.0.0", port=5000)