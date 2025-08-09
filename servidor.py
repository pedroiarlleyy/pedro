from flask import *

app = Flask(__name__)
@app.route('/')
def principal():
    return render_template('principal.html')

@app.route('/cardapio')
def cardapio():
    return render_template('cardapio.html')

@app.route('/pedidos', methods=['GET', 'POST'])
def pedido():
    if request.method == 'POST':
        nome = request.form.get('nome')
        item = request.form.get('item')
        qtd = request.form.get('quantidade')
        return render_template('pedidos.html', enviado=True, nome=nome, item=item, qtd=qtd)
    return render_template('pedidos.html', enviado=False)


app.run()
