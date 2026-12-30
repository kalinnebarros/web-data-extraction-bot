
import logging
import time

from src.extrator import extrair_livros
from src.exportador import salvar_excel
from src.configuracao_log import configurar_log


def main():

    configurar_log()

    inicio = time.perf_counter()

    resumo = {
        "paginas": 0,
        "erros": 0
    }

    logging.info("Iniciando extracao de livros.")

    print("Iniciando extracao de livros...")

    try:

        livros = extrair_livros(resumo)

        logging.info(
            "Total de livros encontrados: %s",
            len(livros)
        )

        if livros:

            salvar_excel(livros)

            logging.info("Planilha salva com sucesso.")

        else:

            logging.warning("Nenhum livro foi encontrado.")

        fim = time.perf_counter()

        tempo_total = fim - inicio

        print("\n========== RESUMO DA EXTRACAO ==========")

        print(f"Livros extraidos: {len(livros)}")

        print(f"Paginas percorridas: {resumo['paginas']}")

        print(f"Erros encontrados: {resumo['erros']}")

        print(f"Tempo total: {tempo_total:.2f} segundos")

        if livros:
            print("Planilha: data/saida/livros_extraidos.xlsx")

        print("========================================")

        logging.info(
            "Resumo: livros=%s, paginas=%s, erros=%s, tempo=%.2f segundos",
            len(livros),
            resumo["paginas"],
            resumo["erros"],
            tempo_total
        )

    except Exception:

        logging.exception("Ocorreu um erro durante a execucao.")

        print("Ocorreu um erro. Consulte o arquivo de logs.")


if __name__ == "__main__":

    main()
