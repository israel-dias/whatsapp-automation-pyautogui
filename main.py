import webbrowser
import pyautogui
from time import sleep


def carregar_telefones(arquivo):
    telefones = []

    with open(arquivo, "r") as f:
        for linha in f:
            telefones.append(linha.strip())

    return telefones


def enviar_mensagem(telefone, mensagem):
    webbrowser.open(f"http://api.whatsapp.com/send?phone={telefone}")

    sleep(10)

    pyautogui.click(1512, 208, duration=1)

    sleep(10)

    pyautogui.write(mensagem)

    sleep(2)

    pyautogui.press("enter")


def main():

    mensagem = "Bom dia! Tudo bem?"

    telefones = carregar_telefones("fones.txt")

    for telefone in telefones:
        enviar_mensagem(telefone, mensagem)
        sleep(5)


if __name__ == "__main__":
    main()