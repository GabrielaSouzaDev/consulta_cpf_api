import requests

cpf = int(input('Digite um CPF: '))
url = f'https://api.cpfhub.io/cpf/{cpf}'
headers = {
    'x-api-key': 'Adicione aqui sua chave API',
    'Accept': 'application/json'
}

response = requests.get(url, headers=headers)
dados = response.json()
print(dados)