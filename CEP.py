import requests

cep = input("Digite o CEP (formato 99999-999): ").strip()
url = f"https://viacep.com.br/ws/{cep}/json/"

try:
    resposta = requests.get(url)
    resposta.raise_for_status()  # verifica erro HTTP

    dados = resposta.json()

    if dados.get("erro"):
        print("CEP inválido!")
    else:
        print(f"""
Endereço:
Rua: {dados.get("logradouro")}
Bairro: {dados.get("bairro")}
Cidade: {dados.get("localidade")}
Estado: {dados.get("uf")}
""")

except requests.exceptions.RequestException:
    print("Erro de conexão com a API!")