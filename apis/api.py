import requests


def PegandoDados ():
    resposta = requests.get("https://jsonplaceholder.typicode.com/todos")

    if resposta.status_code == 200:
        resposta = resposta.json()
        
        for posts in resposta [:5]:
            print(f"Tarefa: {posts['title']} | Concluída: {posts['completed']}")
    elif resposta.status_code == 404:
        return f"Tarefa não encontrada"
    else:
        return f"Falha ao encontrar tarefas"

PegandoDados()