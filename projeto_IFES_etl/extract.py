import pandas as pd
import logging
import os

logger = logging.getLogger(__name__)

def extract(raw_dir):
    
    arquivos = [a for a in os.listdir(raw_dir) if a.endswith('.csv')]
    
    
    
    if not arquivos:
        logger.warning('Nenhum CSV encontrado na pasta raw')
        return {}
    
    dados = {}
    
    for nome_arquivo in arquivos:
        df = pd.read_csv(os.path.join(raw_dir, nome_arquivo), encoding ='latin-1')
        ano = nome_arquivo.split('-')[-1].replace('.csv', '')
        dados[ano] = df
        
        logger.info(f'Arquivo lido: {nome_arquivo} - {len(df)} linhas' )
    return dados
        
    

