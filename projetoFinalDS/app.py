# app.py
from flask import Flask, render_template, request, redirect, url_for
from model import ItemEstoque

app = Flask(__name__)

@app.route('/')
def index():
    itens = ItemEstoque.todos()
    return render_template('lista_estoque.html', itens=itens)

@app.route('/novo')
def novo():
    return render_template('form_estoque.html', item=None)

@app.route('/salvar', methods=['POST'])
def salvar():
    item = ItemEstoque(
        codigo=request.form['codigo'],
        nome=request.form['nome'],
        quantidade=request.form['quantidade'],
        preco=request.form['preco']
    )
    item.salvar()
    return redirect(url_for('index'))

@app.route('/editar/<int:id>')
def editar(id):
    item = ItemEstoque.por_id(id)
    return render_template('form_estoque.html', item=item)

@app.route('/atualizar/<int:id>', methods=['POST'])
def atualizar(id):
    item = ItemEstoque(
        id=id,
        codigo=request.form['codigo'],
        nome=request.form['nome'],
        quantidade=request.form['quantidade'],
        preco=request.form['preco']
    )
    item.salvar()
    return redirect(url_for('index'))

@app.route('/deletar/<int:id>')
def deletar(id):
    ItemEstoque.deletar(id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)