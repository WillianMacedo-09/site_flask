from comunidadeimpressionadora import app, database
from comunidadeimpressionadora import models  # registra o modelo Usuario

if __name__ == '__main__':
    with app.app_context():
        database.create_all()  # cria as tabelas que ainda não existem
    app.run(debug=True)