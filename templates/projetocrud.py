from flask import Flask, render_template, request, redirect
import pymysql

app = Flask(__name__, template_folder='../templates')

db = pymysql.connect(
    host="localhost",
    user="root",
    password="",  # sua senha
    database=""
)
cursor = db.cursor()

@app.route("/")
def index():
    cursor.execute("SELECT * FROM produtos_cadastro")
    produtos = cursor.fetchall()
    return render_template("index.html", produtos=produtos)

@app.route("/cadastrar", methods=["GET", "POST"])
def cadastrar():
    if request.method == "POST":
        nome = request.form["nome"]
        quantidade = request.form["quantidade"]
        preco = request.form["preco"]
        data_item = request.form["data_item"]

        sql = "INSERT INTO produtos_cadastro (nome_prod, quantidade, preco, data_item) VALUES (%s, %s, %s, %s)"
        val = (nome, quantidade, preco, data_item)
        cursor.execute(sql, val)
        db.commit()
        return redirect("/")
    return render_template("cadastrar.html")

@app.route("/deletar/<int:id>")
def deletar(id):
    cursor.execute("DELETE FROM produtos_cadastro WHERE id = %s", (id,))
    db.commit()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)