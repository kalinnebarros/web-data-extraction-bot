
import logging

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options


def extrair_dados_livro(elemento):

    titulo = elemento.find_element(
        By.CSS_SELECTOR, "h3 a"
    ).get_attribute("title")

    preco = elemento.find_element(
        By.CLASS_NAME, "price_color"
    ).text

    disponibilidade = elemento.find_element(
        By.CLASS_NAME, "availability"
    ).text.strip()

    avaliacao = elemento.find_element(
        By.CSS_SELECTOR, "p.star-rating"
    ).get_attribute("class").split()[-1]

    link = elemento.find_element(
        By.CSS_SELECTOR, "h3 a"
    ).get_attribute("href")

    livro = {
        "titulo": titulo,
        "preco": preco,
        "disponibilidade": disponibilidade,
        "avaliacao": avaliacao,
        "link": link
    }

    return livro


def extrair_livros(resumo=None):

    if resumo is None:
        resumo = {
            "paginas": 0,
            "erros": 0
        }

    opcoes = Options()
    opcoes.add_argument("--headless")

    navegador = webdriver.Chrome(options=opcoes)

    livros = []

    try:
        navegador.get("https://books.toscrape.com/")

        while True:

            resumo["paginas"] += 1

            elementos = navegador.find_elements(
                By.CLASS_NAME, "product_pod"
            )

            for elemento in elementos:

                try:

                    livro = extrair_dados_livro(elemento)

                    livros.append(livro)

                except Exception:

                    resumo["erros"] += 1

                    logging.exception(
                        "Erro ao extrair um livro."
                    )

                    continue

            proximas_paginas = navegador.find_elements(
                By.CSS_SELECTOR, "li.next a"
            )

            if not proximas_paginas:
                break

            proximo_link = proximas_paginas[0].get_attribute("href")

            navegador.get(proximo_link)

        return livros

    finally:
        navegador.quit()


if __name__ == "__main__":

    resultado = extrair_livros()

    for livro in resultado:
        print(livro)

    print(f"\nTotal de livros encontrados: {len(resultado)}")
