
import pandas as pd
import os


def salvar_excel(livros):

    # Verifica se a pasta de saída existe
    os.makedirs("data/saida", exist_ok=True)

    # Transforma os livros em uma tabela
    tabela = pd.DataFrame(livros)

    # Define onde a planilha será salva
    caminho = "data/saida/livros_extraidos.xlsx"

    # Exporta a tabela para Excel
    tabela.to_excel(caminho, index=False)

    print(f"Planilha criada com sucesso: {caminho}")
