\# Web Data Extraction Bot



\## Sobre o projeto



Este projeto consiste em um robô de extração automatizada de dados da web, desenvolvido em Python utilizando Selenium.



O sistema acessa o site \[Books to Scrape](https://books.toscrape.com/), percorre automaticamente suas páginas e coleta informações sobre os livros disponíveis.



Após a extração, os dados são organizados e exportados para uma planilha Excel.



O projeto foi desenvolvido com o objetivo de praticar automação web, coleta e organização de dados, tratamento de erros e testes automatizados.



\## Funcionalidades



\- Acesso automatizado ao site utilizando Selenium.

\- Navegação automática entre as páginas.

\- Extração de título, preço, disponibilidade, avaliação e link dos livros.

\- Organização dos dados utilizando Pandas.

\- Exportação dos resultados para Excel.

\- Registro de erros e informações de execução em arquivos de log.

\- Contabilização de livros extraídos, páginas percorridas e erros encontrados.

\- Testes automatizados utilizando Pytest.



\## Tecnologias utilizadas



\- \*\*Python:\*\* linguagem utilizada no desenvolvimento.

\- \*\*Selenium:\*\* automação do navegador e extração de informações.

\- \*\*Pandas:\*\* organização dos dados em formato de tabela.

\- \*\*OpenPyXL:\*\* suporte à geração de arquivos Excel.

\- \*\*Pytest:\*\* execução de testes automatizados.

\- \*\*Logging:\*\* registro de informações e erros durante a execução.



\## Estrutura do projeto



```text

web-data-extraction-bot/

│

├── data/

│   └── saida/

│       └── livros\_extraidos.xlsx

│

├── logs/

│   └── extracao.log

│

├── src/

│   ├── \_\_init\_\_.py

│   ├── main.py

│   ├── extrator.py

│   ├── exportador.py

│   └── configuracao\_log.py

│

├── tests/

│   └── test\_extrator.py

│

├── requirements.txt

└── README.md

```



\## Como executar o projeto



\### 1. Clonar o repositório



```bash

git clone https://github.com/SEU\_USUARIO/web-data-extraction-bot.git

```



\### 2. Acessar a pasta



```bash

cd web-data-extraction-bot

```



\### 3. Criar um ambiente virtual



```bash

python -m venv .venv

```



\### 4. Ativar o ambiente virtual



No Windows:



```bash

.venv\\Scripts\\activate

```



\### 5. Instalar as dependências



```bash

pip install -r requirements.txt

```



\### 6. Executar o projeto



```bash

python -m src.main

```



Após a execução, os dados extraídos serão salvos em:



```text

data/saida/livros\_extraidos.xlsx

```



\## Executar os testes



Para executar os testes automatizados:



```bash

python -m pytest -v

```



Os testes verificam o retorno da função de extração de dados de um livro, a presença dos campos necessários e a precisão das informações coletadas.



\## Resultado da execução



Em uma execução de referência, o sistema apresentou os seguintes resultados:



| Indicador | Resultado |

|---|---:|

| Livros extraídos | 1.000 |

| Páginas percorridas | 50 |

| Erros encontrados | 0 |

| Tempo de execução | 62,65 segundos |



\## Aprendizados



Durante o desenvolvimento, foram praticados conceitos importantes:



\- Automação de tarefas utilizando Python.

\- Navegação e coleta de dados em páginas web.

\- Manipulação e organização de dados.

\- Geração automatizada de planilhas.

\- Tratamento de exceções.

\- Registro de logs.

\- Criação de testes automatizados.

\- Organização de projetos Python em módulos.



\## Fonte dos dados



Os dados utilizados neste projeto são provenientes do site demonstrativo \[Books to Scrape](https://books.toscrape.com/), disponibilizado para prática de web scraping.



\---



\*\*Desenvolvido como projeto de portfólio para estudos de Python e automação.\*\*

