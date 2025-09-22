#0. imports necessários para a atomação
import pyautogui #biblioteca com ferramentas de automação (teclado, mouse)
import pandas as pd #biblioteca para manipular e ler planilhas ou dados
import time # biblioteca para fazer pausas necessárias

#0.1 importar base de dados
base = pd.read_csv('produtos.csv')

#1.Passo: Acessar o site

pyautogui.press('win')
pyautogui.write('edge')
pyautogui.press('enter')
time.sleep(0.5)


#2.Passo: Realizar o login
pyautogui.write('https://dlp.hashtagtreinamentos.com/python/intensivao/login')
pyautogui.press('enter')
time.sleep(3)

pyautogui.click(x=741, y=360)
pyautogui.write('jonathan@gmail')
pyautogui.press('tab')
pyautogui.write('1234')
pyautogui.press('enter')
time.sleep(5)

#3.Passo: Preencher campos e salvar

for linha in base.index: #pada cada linha (index significa linha) executar as tarefas
    pyautogui.click(x=601, y=246) #clica na primeira caixa
    pyautogui.write(base.loc[linha, 'codigo']) #planilha.loc[linha, coluna]
    pyautogui.press("tab")
    pyautogui.write(base.loc[linha, 'marca'])
    pyautogui.press("tab")
    pyautogui.write(base.loc[linha, 'tipo'])
    pyautogui.press("tab")
    pyautogui.write(str(base.loc[linha, 'categoria']))
    pyautogui.press("tab")
    pyautogui.write(str(base.loc[linha, 'preco_unitario']))
    pyautogui.press("tab")
    pyautogui.write(str(base.loc[linha, 'custo']))
    pyautogui.press("tab")
    if str(base.loc[linha, 'obs']) != "nan":
        pyautogui.write(str(base.loc[linha, 'obs']))
    pyautogui.press("enter")
#4.Repetir o processo até todas as linhas da planilha serem preenchidas 
