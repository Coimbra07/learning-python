import requests

novo_post ={
    "title": "Meu post",
    "body": "Conteúdo do post",
    "userId": 1
    }

resposta = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json=novo_post
)

print(resposta.status_code)
print(resposta.json)