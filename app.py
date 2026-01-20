from flask import Flask, jsonify, request

app = Flask(__name__)

livros = [
    {
        'id': 1,
        'titulo': 'Acotar',
        'autor': 'Sarah J. Maas'
    },
    {
        'id': 2,
        'titulo': 'Trono de Vidro',
        'autor': 'Sarah J. Maas'
    },
    {
        'id': 3,
        'titulo': 'Chama de Ferro',
        'autor': 'Rebecca Yarros'
    },
    {
        'id': 4,
        'titulo': 'Caçador sem Coração',
        'autor': 'Kristen Ciccarelli'
    },
]


#consultar todos
@app.route('/livros', methods=['GET'])
def obter_livros():
    return jsonify(livros)

#consultar por id
@app.route('/livros/<int:id>', methods=['GET'])
def obter_livro_por_id(id):
    for livro in livros:
       if livro.get('id') == id:
           return jsonify(livro) 

#editar por id
@app.route('/livros/<int:id>', methods=['PUT'])
def editar_livro_por_id(id):
  livro_alterado =  request.get_json()
  for indice, livro in enumerate(livros):
      if livro.get('id') == id:
          livros[indice].update(livro_alterado)
          return jsonify(livros[indice])
      
#Criar
@app.route('/livros', methods=['POST'])
def incluir_novo_livro():
    livro_novo = request.get_json()
    livros.append(livro_novo)
    return jsonify(livros)   

#Excluir livro
@app.route('/livros/<int:id>', methods=['DELETE'])
def excluir_livro(id):
    for indice, livro in enumerate(livros):
        if livro.get('id') == id:
            del livros[indice]
            return jsonify(livros)

app.run(port=5000, host= 'localhost', debug=True)