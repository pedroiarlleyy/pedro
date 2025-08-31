from flask import *

pedidos_recebidos = []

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
        qtd = int(request.form.get('quantidade', '0'))

        precos = {
            'Hambúrguer de Siri': 22.00,
            'Duplo de Siri': 28.00,
            'Bob Burguer': 24.00,
            'Sarah Burguer': 15.00,
        }

        valor_unitario = precos.get(item, 0)
        valor_total = qtd * valor_unitario

        if nome and item and qtd > 0:
            pedidos_recebidos.append({
                'nome': nome,
                'item': item,
                'qtd': qtd,
                'valor_total': valor_total
            })

        return render_template('pedidos.html', enviado=True, nome=nome, item=item, qtd=qtd)
    return render_template('pedidos.html', enviado=False)

@app.route('/clientes')
def pedidos_clientes():
    return render_template('clientes.html', pedidos=pedidos_recebidos)


app.run()