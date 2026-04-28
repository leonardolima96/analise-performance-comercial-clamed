from src.extract.extract_data import extract_data
from src.transform.transform_silver import transform_silver
from src.transform.transform_gold import transform_gold
from src.load.load_postgres import load_to_postgres
from src.utils.logger import setup_logger
from src.transform.transform_gold import transform_gold

import logging

if __name__ == "__main__":
    setup_logger()

    try:
        logging.info("Iniciando pipeline")

        extract_data()
        transform_silver()
        transform_gold()
        load_to_postgres()

        logging.info("Pipeline finalizado com sucesso!")

    except Exception as e:
        logging.error(f"Erro no pipeline: {e}")