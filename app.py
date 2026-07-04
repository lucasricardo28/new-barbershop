from flask import Flask, make_response, jsonify, request
from bd import Clients

app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False

def show_response(_message: str, _data:list[any], _per_page:int = 1):
    return jsonify(
            message = _message,
            data = _data,
            per_page = _per_page
        )

@app.route('/clients', methods=['GET'])
def index():
    return make_response(
        show_response("Listando todos os veículos.", Clients, len(Clients))
    )

app.run()