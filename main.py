from flask import Flask, jsonify, request

app = Flask(__name__)

# dados fictícios para nossa API
nomes_1 = [
    {"id": 1, "nome": "Galo preto", "idade": 21},
    {"id": 2, "nome": "Galo cego", "idade": 22}
]

# rota inicial
@app.route("/")
def home():
    return "🚀 API de nomes funcionando"

# Rota GET - listar todos os nomes
@app.route('/nomes_1', methods=['GET'])
def get_nomes():
    return jsonify(nomes_1)

# Rota POST - adicionar novo aluno
@app.route('/nomes_1', methods=['POST'])
def add_aluno():
    novo_nome = request.get_json()
    nomes_1.append(novo_nome)
    return jsonify({"mensagem": "Aluno adicionado com sucesso!", "aluno": novo_nome}), 201

# Rota PUT - atualizar aluno pelo id
@app.route('/nomes_1/<int:id>', methods=['PUT'])
def update_aluno(id):
    dados = request.get_json()
    for pessoa in nomes_1:
        if pessoa['id'] == id:
            pessoa['nome'] = dados.get('nome', pessoa['nome'])
            pessoa['idade'] = dados.get('idade', pessoa['idade'])
            return jsonify({"mensagem": "Aluno atualizado!", "aluno": pessoa})
    return jsonify({"erro": "Aluno não encontrado"}), 404

# Rota DELETE - remover aluno pelo id
@app.route('/nomes_1/<int:id>', methods=['DELETE'])
def delete_aluno(id):
    for pessoa in nomes_1:
        if pessoa['id'] == id:
            nomes_1.remove(pessoa)
            return jsonify({"mensagem": "Aluno removido com sucesso!"})
    return jsonify({"erro": "Aluno não encontrado"}), 404


if __name__ == "__main__":
    app.run(debug=True)


"""
EM API OS COMANDOS VÃO SER  "POSTMAN"

GET → usado para consultar/listar dados. " Vai Puxar os dados" # http://127.0.0.1:5000/nomes_1

POST → usado para criar/adicionar novos dados. " não precisa usar o id" para usar precisa ir em bory e jogar uma informção da API

PUT → usado para atualizar dados existentes.

DELETE → usado para remover dados. "BASTA VC USAR O / E O NUMERO DA LINHA QUE VC QUER DELETAR "s

"""
