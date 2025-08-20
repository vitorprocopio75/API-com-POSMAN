from flask import Flask, request, jsonify

app = Flask(__name__)

# Base de dados em memória (lista de dicionários)
alunos = [
    {"id": 1, "nome": "João", "idade": 20},
    {"id": 2, "nome": "Maria", "idade": 22},
]

# Rota GET - listar todos os alunos
@app.route('/alunos', methods=['GET'])
def get_alunos():
    return jsonify(alunos)

# Rota POST - adicionar novo aluno
@app.route('/alunos', methods=['POST'])
def add_aluno():
    novo_aluno = request.get_json()
    alunos.append(novo_aluno)
    return jsonify({"mensagem": "Aluno adicionado com sucesso!", "aluno": novo_aluno}), 201

# Rota PUT - atualizar aluno pelo id
@app.route('/alunos/<int:id>', methods=['PUT'])
def update_aluno(id):
    dados = request.get_json()
    for aluno in alunos:
        if aluno['id'] == id:
            aluno['nome'] = dados.get('nome', aluno['nome'])
            aluno['idade'] = dados.get('idade', aluno['idade'])
            return jsonify({"mensagem": "Aluno atualizado!", "aluno": aluno})
    return jsonify({"erro": "Aluno não encontrado"}), 404

# Rota DELETE - remover aluno pelo id
@app.route('/alunos/<int:id>', methods=['DELETE'])
def delete_aluno(id):
    for aluno in alunos:
        if aluno['id'] == id:
            alunos.remove(aluno)
            return jsonify({"mensagem": "Aluno removido!"})
    return jsonify({"erro": "Aluno não encontrado"}), 404


if __name__ == '__main__':
    app.run(debug=True)
