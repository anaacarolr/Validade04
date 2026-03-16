from flask import Flask, jsonify
from flask_pydantic_spec import FlaskPydanticSpec
from datetime import datetime
from dateutil.relativedelta import relativedelta

app = Flask(__name__)

spec = FlaskPydanticSpec('flask', title='API Validade SENAI', version='1.0.0')
spec.register(app)


@app.route('/')
def home():
    return 'api de Validade'


@app.route('/validade/<quantidade>/<unidade>')
def calcular_validade(quantidade, unidade):
    quantidade = int(quantidade)
    data_hoje = datetime.today()
    data_vencimento = data_hoje  #data de hoje
    if unidade == 'days':
        data_vencimento = data_hoje + relativedelta(days=quantidade)
    elif unidade == 'weeks':
        data_vencimento = data_hoje + relativedelta(weeks=quantidade)
    elif unidade == 'months':
        data_vencimento = data_hoje + relativedelta(months=quantidade)
    elif unidade == 'years':
        data_vencimento = data_hoje + relativedelta(years=quantidade)

    return jsonify({
        "data_cadastro": data_hoje.strftime("%d-%m-%Y"),
        "prazo_validade": f"{quantidade} {unidade}",
        "data_vencimento": data_vencimento.strftime("%d-%m-%Y")
    })


if __name__ == '__main__':
    app.run(debug=True)