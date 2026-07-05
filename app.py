import hashlib
import os
from flask_ckeditor import CKEditor
from flask import Flask, render_template, request, make_response, session, redirect, url_for
from articles import Article
from markdownify import markdownify as md



app = Flask("__name__")
app.config['TEMPLATES_AUTO_RELOAD'] = True
app.jinja_env.auto_reload = True

app.secret_key = "bankaidattebayo"

users = {
    "admin":"b221d9dbb083a7f33428d7c2a3c3198ae925614d70210e28716ccaa7cd4ddb79"
}

app.config['CKEDITOR_PKG_TYPE'] = 'full' 
ckeditor = CKEditor(app)



@app.route("/set-session")
def set_session():
    session["user_id"] = 1
    return "Session set"

@app.route("/get-session")
def get_session():
    return f"user_id = {session["user_id"]}" 

@app.route("/first-time")
def first_time():
    if "seen" not in request.cookies:
        response = make_response("You are new here.")
        response.set_cookie("seen", "1")
        return response
    seen = int(request.cookies["seen"])
    response = make_response(f"I have seen you before {seen} times.")
    response.set_cookie("seen", str(seen+1))
    return response

@app.route("/")
def blog():
    articles= Article.all()
    return render_template("blog.html", articles = articles)

@app.get("/admin")
def admin_page():
    if "user" in session:
        return render_template("admin.html")
    return render_template("login.html")

@app.get("/logout")
def logout():
    del session["user"]
    return redirect(url_for('blog')) 

@app.post("/admin")
def admin_login():
    username = request.form["username"]
    password = request.form["password"]

    if username not in users:
        return render_template("login.html", error="Password or Username is incorrect!")
    hashed = hashlib.sha256(password.encode()).hexdigest()
    if users[username] != hashed:
        return render_template("login.html", error="Password or Username is incorrect!")
    session["user"] = username
    return render_template("admin.html")

@app.route("/blog/<slug>")
def article(slug: str):
    articles= Article.all()
    article = articles[slug]
    return render_template("article.html", article=article)

@app.route('/write', methods=['GET', 'POST'])
def new_post():
    if request.method == 'POST':
        title = request.form.get("title")
        new_article = request.form.get('ckeditor') 
        # md_format = md(new_article)
        article_name = f"{title}.html"
        # article_name = f"{title}.md"
        file_path = os.path.join("articles", article_name)

        with open(file_path, "w", encoding="utf-8") as file:
            file.write(new_article)
        
        return redirect('/admin')
    return render_template('admin.html')

if __name__ == "__main__":
    app.run(port=4300, debug=True)
