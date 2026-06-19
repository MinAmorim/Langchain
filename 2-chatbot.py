import os
from dotenv import load_dotenv
import openai
from colorama import Fore, Style, init 

init(autoreset=True)
load_dotenv(override=True) #carrega as variáveis do arquivo .env/
client = openai.Client() #cria um cliente da openai

def geracao_texto(mensagens):
    resposta = client.chat.completions.create( #envia uma mensagem para o modelo da openai
        messages=mensagens,
        model = "gpt-3.5-turbo-0125",
        temperature=0,
        max_tokens=1000,
        stream=True
    )
    print(f"{Fore.CYAN}Bot:", end="")
    texto_completo="" #guardar toda resposta do modelo
    for resposta_stream in resposta:
        texto = resposta_stream.choices[0].delta.content
        if texto:
            print(texto, end="")
            texto_completo += texto
    print()
    mensagens.append({"role": "assistant", "content": texto_completo}) #adiciona resposta do bot na conversa.
    return mensagens
if __name__ == "__main__":
    print(f"{Fore.YELLOW}Bem vindo ao Chatbot")
    mensagens = []
    while True:
        in_user = input(f"{Fore.GREEN}user: {Style.RESET_ALL}") #entrada do usuário
        mensagens.append({"role":"user", "content": in_user})#entrada do usuário, adiciona pergunta no histórico
        mensagens = geracao_texto(mensagens) #Gera resposta, envia conversa para API e recebe resposta