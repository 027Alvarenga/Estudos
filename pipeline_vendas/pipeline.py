from config import INPUT_DIR
from extract import extract
from transform import transform
from load import load
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

def run():
    
    logger.info("Início do Processo de ETL")
    
    logger.info("Processo de Extração")
    resultado = extract(INPUT_DIR)
    
    logger.info("Processo de Transformação")
    dados_tratados = transform(resultado)
    
    logger.info("Processo de Carregamento de Dados")
    load(dados_tratados)
    

if __name__ == '__main__':
    run()