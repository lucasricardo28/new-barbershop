from flask import Flask, make_response, jsonify, request
import mysql.connector
from mysql.connector import Error
import uuid

app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False

conexao = mysql.connector.connect(
    host='localhost',       # Ou o IP do servidor do banco de dados
    database='new_barbershop',   # Nome do seu banco de dados
    user='root',            # Seu usuário do MySQL
    password='root'    # Sua senha do MySQL
)

def show_response(_message: str, _data:list[any], _per_page:int = 1):
    ''' RETURN FORMATED RESPONDE WITH JSON FORMAT'''
    return jsonify(
            message = _message,
            data = _data,
            per_page = _per_page
        )

@app.route('/clients', methods=['GET'])
def index():
    ''' LIST ALL CLIENTE '''
    my_cursor = conexao.cursor()
    my_cursor.execute('SELECT * FROM clientes')
    fetch_all_clients = my_cursor.fetchall()

    client_list = list()
    for client in fetch_all_clients:
        client_list.append(
            {
                "uuid": client[0],
                "name": client[1],
                "phone": client[2],
                "create_at": client[5],
            }
        )

    #conexao.close()

    return make_response(
        show_response("Listando todos os Clientes.", client_list, len(client_list))
    )

@app.route('/clients', methods=['POST'])
def store():
    ''' STORE NEW CLIENTE '''
    client_request = request.json

    uuid_generate = uuid.uuid4()
    my_cursor = conexao.cursor()
    sql = f"INSERT INTO clientes (id, nome, telefone) VALUES ('{uuid_generate}', '{client_request['name']}', '{client_request['fone']}');"
    my_cursor.execute(sql)
    conexao.commit()

    #conexao.close()
    client_list = list()
    client_list.append(
        {
            "uuid": uuid_generate,
            "name": client_request['name'],
            "phone": client_request['fone']
        }
    )

    return make_response(
        show_response(
            "Cliente cadastrado", 
            client_list
        )
    )

@app.route('/clients/<string:item_id>', methods=['PUT'])
def update(item_id):
    ''' UPDATE CLIENTE '''
    my_cursor = conexao.cursor()
    sql = f"SELECT * FROM clientes where id = '{item_id}' limit 1;"
    my_cursor.execute(sql)

    fetch_data = my_cursor.fetchall()
    
    if not fetch_data:
        return make_response(
                show_response("Nenhum registro encontrado", [])
            )
    
    for client in fetch_data:
        if item_id != client[0]:
            return make_response(
                show_response("Nenhum registro encontrado", [])
            )
        
    dados_novos = request.json

    sql = f"UPDATE clientes SET telefone='{dados_novos['fone']}',nome='{dados_novos['name']}'WHERE id='{item_id}'"
    my_cursor.execute(sql)
    conexao.commit()

    #conexao.close()
    client_list = []
    client_list.append(
        {
            "uuid": item_id,
            "name": dados_novos['name'],
            "phone": dados_novos['fone']
        }
    )

    return make_response(
                show_response("Registro ataulizado com sucesso!", client_list)
            )


app.run()