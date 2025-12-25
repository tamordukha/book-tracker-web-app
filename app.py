from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
books = []
next_id = 1 

@app.route("/")
def index():
    return render_template('books.html', books=books)

@app.route("/add", methods=["GET", "POST"])
def add_book():
    global next_id
    
    if request.method == "POST":
        title = request.form.get("title")
        author = request.form.get("author")
        status = request.form.get("status")
        rating = request.form.get("rating")
        notes = request.form.get("notes")

        books.append({
            "id": next_id,
            "title": title, 
            "author": author, 
            "status": status, 
            "rating": rating, 
            "notes": notes
        })
        
        next_id += 1
        return redirect("/")
    
    return render_template("add_book.html")

@app.route("/edit/<int:book_id>", methods=["GET", "POST"])
def edit_book(book_id):

    book = None
    for b in books:
        if b["id"] == book_id:
            book = b
            break
    
    if not book:
        return "Book not found", 404
    
    if request.method == "POST":
        book["title"] = request.form.get("title")
        book["author"] = request.form.get("author")
        book["status"] = request.form.get("status")
        book["rating"] = request.form.get("rating")
        book["notes"] = request.form.get("notes")
        
        return redirect("/")
    
    return render_template("edit_book.html", book=book)

@app.route("/delete/<int:book_id>")
def delete_book(book_id):
    for b in books:
        if b["id"] == book_id:
            books.remove(b)
            return redirect("/")

    return "Book not found", 404


    


if __name__ == "__main__":
    app.run(debug=True)