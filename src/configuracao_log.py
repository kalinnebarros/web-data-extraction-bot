
import logging
import os


def configurar_log():

    # Cria a pasta de logs, caso ela nao exista
    os.makedirs("logs", exist_ok=True)

    # Configura como os registros serao armazenados
    logging.basicConfig(
        filename="logs/extracao.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        encoding="utf-8"
    )
