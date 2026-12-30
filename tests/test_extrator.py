
from unittest.mock import Mock

from src.extrator import extrair_dados_livro


def criar_elemento_simulado():

    elemento = Mock()

    titulo = Mock()
    titulo.get_attribute.return_value = "A Light in the Attic"

    preco = Mock()
    preco.text = "£51.77"

    disponibilidade = Mock()
    disponibilidade.text = " In stock "

    avaliacao = Mock()
    avaliacao.get_attribute.return_value = "star-rating Three"

    link = Mock()
    link.get_attribute.return_value = "https://books.toscrape.com/catalogue/example"

    elemento.find_element.side_effect = [
        titulo,
        preco,
        disponibilidade,
        avaliacao,
        link
    ]

    return elemento


def test_extrair_dados_livro_retorna_dicionario():

    elemento = criar_elemento_simulado()

    resultado = extrair_dados_livro(elemento)

    assert isinstance(resultado, dict)


def test_livro_possui_todos_os_campos():

    elemento = criar_elemento_simulado()

    resultado = extrair_dados_livro(elemento)

    campos = [
        "titulo",
        "preco",
        "disponibilidade",
        "avaliacao",
        "link"
    ]

    for campo in campos:
        assert campo in resultado


def test_dados_do_livro_sao_extraidos_corretamente():

    elemento = criar_elemento_simulado()

    resultado = extrair_dados_livro(elemento)

    assert resultado["titulo"] == "A Light in the Attic"
    assert resultado["preco"] == "£51.77"
    assert resultado["disponibilidade"] == "In stock"
    assert resultado["avaliacao"] == "Three"
    assert resultado["link"] == "https://books.toscrape.com/catalogue/example"

