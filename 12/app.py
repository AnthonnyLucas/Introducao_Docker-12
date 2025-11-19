# Importa a biblioteca Flask
from flask import Flask

# Cria a instância da aplicação
app = Flask(__name__)

# Define a rota principal
@app.route('/')
def hello_world():
    # Retorna uma mensagem simples
    return 'Olá, Docker! Aplicação Flask rodando na porta 5000.'

# Bloco de execução principal
if __name__ == '__main__':
    # Roda a aplicação na porta 5000 e acessível de qualquer IP (0.0.0.0)
    app.run(host='0.0.0.0', port=5000)