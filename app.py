from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
books = []

@app.route("/")
def index():
    return render_template('books.html', books=books)


@app.route("/add", methods=["GET", "POST"])
def add_book():
    if request.method == "POST":
        title = request.form.get("title")
        author = request.form.get("author")
        status = request.form.get("status")
        rating = request.form.get("rating")
        notes = request.form.get("notes")

        books.append({"title":title, 
                           "author":author, 
                           "status":status, 
                           "rating":rating, 
                           "notes":notes})

        return redirect("/")
    return render_template("add_book.html")

@app.route("/edit", methods=["GET", "POST"])
def edit_book():
    if request.method == "POST":
        


if __name__ == "__main__":
    app.run(debug=True)
