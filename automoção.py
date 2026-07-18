import pyautogui
import pandas as pd
import time
import pyperclip
import os
from dotenv import load_dotenv

load_dotenv() # Carrega variáveis de ambiente no arquivo .env

url = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
login = os.getenv("LOGIN_SISTEMA")
senha = os.getenv("SENHA_SISTEMA")

# passo 1: abrir o navegador (brave); navegador; site:
pyautogui.press("win")
time.sleep(3)
pyautogui.write("brave")
time.sleep(3)
pyautogui.press("enter")
time.sleep(2)
pyautogui.hotkey("ctrl", "t")
time.sleep(1)

# utilizo pyperclip para garantir que não ocorra erros na digitação do url
pyperclip.copy(url)
pyautogui.hotkey("ctrl", "v")
time.sleep(2)
pyautogui.press("enter")
time.sleep(1)

# passo 2: inserir usuário e senha
pyautogui.click(x=683, y=384)
time.sleep(3)
pyautogui.write(login)
time.sleep(3)
pyautogui.press("tab")
time.sleep(1)
pyautogui.write(senha)
time.sleep(3)
pyautogui.press("enter")

# passo 3: cadastrar os negócios
tabela = pd.read_csv("produtos.csv")
print(tabela)

for linha in tabela.index:
    pyautogui.click(x=653, y=294)
    
    codigo = tabela.loc[linha, "codigo"]
    pyautogui.write(str(codigo))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "marca"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "tipo"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "categoria"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "preco_unitario"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "custo"]))
    pyautogui.press("tab")
    obs = tabela.loc[linha, "obs"]
    if not pd.isna(obs):
        pyautogui.write(str(tabela.loc[linha, "obs"]))          
    time.sleep(2)
    pyautogui.press("enter")
    pyautogui.scroll(5000)
