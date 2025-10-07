from flask import Flask,render_template,request,redirect
import sqlite3

app=Flask(__name__)

def db():
    conn=sqlite3.connect("messages.db")
    conn.row_factory=sqlite3.Row
    return conn

@app.route("/")
def index():
    conn=db()
    messages=conn.execute("SELECT * FROM messages ORDER BY id DESC").fetchall()
    conn.close()
    return render_template("index.html",messages=messages)

@app.route("/add",methods=["POST"])
def add_message():
    content=request.form["content"]
    user_id = request.form.get('user_id', 'anonymous').strip()
    if content and user_id:
        conn=db()
        conn.execute("INSERT INTO messages (user_id,content) VALUES (?,?)",(user_id,content,))
        conn.commit()
        conn.close()
    return redirect("/")

@app.route("/delete/<int:id>",methods=["POST"])
def delete_message(id):
    conn=db()
    conn.execute("DELETE FROM messages WHERE id = ?",(id,))
    conn.commit()
    conn.close()
    return redirect("/")

if __name__=="__main__":
    app.run(debug=True)