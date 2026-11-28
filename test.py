from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from tkinter import messagebox
from tqdm import tqdm
import os
import glob
import pandas as pd



def iniciar_automacao():
    chrome_options = Options()

    condicao_exe = messagebox.askquestion(
        title="Atenção!", 
        message="Deseja executar o programa?"
    )

    if condicao_exe == "no":
        return()
    
    else:
        caminho = r"C:\Users\marco\OneDrive\Documentos\PROGRAMACAO PYTHON\PROJETOS SELENIUM"
        arquivos_excel = glob.glob(os.path.join(caminho, "*.csv*"))

        if not arquivos_excel:
            messagebox.showerror(
                title="Erro",
                message="Nenhum arquivo encontrado na pasta""\\PROJETOS SELENIUM"
            )
            return()
        
        else:
            pergunta = messagebox.askyesnocancel(
                title="Atenção!", 
                message="Deseja executar em segundo plano?"
            )
            
            if  pergunta is True:
                messagebox.showinfo(
                    title="Menssagem", 
                    message="Executando em segundo plano!"
                ) 

                chrome_options.add_argument("--headless=new") 
                chrome_options.add_argument("--disable-gpu")
                chrome_options.add_argument("--window-size=1920,1080")

            elif pergunta is False:
                messagebox.showinfo(
                    title="Atenção!",
                    message="Ok, atentar-se em não utilizar a janela da API durante execução!"
                )
            
            else:
                return()

            navegador = webdriver.Chrome(options=chrome_options) # Conectar ao navegador Chrome
            navegador.get("https://dlp.hashtagtreinamentos.com/python/intensivao/login") # Abrir o navegador Chrome
            navegador.maximize_window()
            
            login = navegador.find_element(
                By.ID, 
                "email"
            )
            login.send_keys("marcos.maximiliano1994@gmail.com")

            senha = navegador.find_element(
                By.ID, 
                "password"
            )
            senha.send_keys("Piragibe123")

            logar = navegador.find_element(
                By.ID, 
                "pgtpy-botao"
            )
            logar.click() 

            arquivo_csv = arquivos_excel[0]  
            tabela = pd.read_csv(arquivo_csv)

            for linha in tqdm(tabela.index, desc="Processo em Andamento"):
                navegador.find_element(By.ID, "codigo").send_keys(tabela.loc[linha, "codigo"])
                navegador.find_element(By.ID, "marca").send_keys(tabela.loc[linha, "marca"])
                navegador.find_element(By.ID, "tipo").send_keys(tabela.loc[linha, "tipo"])
                navegador.find_element(By.ID, "categoria").send_keys(str(tabela.loc[linha, "categoria"]))
                navegador.find_element(By.ID, "preco_unitario").send_keys(str(tabela.loc[linha, "preco_unitario"]))
                navegador.find_element(By.ID, "custo").send_keys(str(tabela.loc[linha, "custo"]))
                
                obs = navegador.find_element(By.ID, "obs")
                valor_obs = tabela.loc[linha, "obs"]
                
                if pd.notna(valor_obs):
                    obs.send_keys(str(valor_obs))

                enviar = navegador.find_element(
                    By.ID, 
                    "pgtpy-botao"
                )
                enviar.click()
                     
            messagebox.showinfo(
                title="Menssagem", 
                message="Processo finalizado com sucesso!"
            )

iniciar_automacao()
