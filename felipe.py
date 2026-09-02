import requests

url_api = "https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL"

# 2. fazer a requisicao GET
resposta = requests.get(url_api)

# 3. verificar status do retorno
if resposta.staus_code == 200:
    dados = resposta.json()
    print("conexao estabelecida com sucesso")
else: print(f"erro na requisicao: {respostas.status_code}")

# continuando o tratamento dos dados JSON retornados
cotacao_dolar = dados["USDBRL"]["bid"]
nome_moeda = dados["USDBRL"]["name"]

# exibicao amigavel dos dados
print(f"moeda: {nome_moeda}")
print(f"valor atual de compra: R$ (float(cotacao_dolar):.2f")
    