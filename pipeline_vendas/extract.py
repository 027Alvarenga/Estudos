import os
import pandas as pd
import logging

logger = logging.getLogger(__name__)

def extract(input_dir):
    arquivos = [f for f in os.listdir(input_dir) if f.endswith('.csv')]
    
    
    if not arquivos:
         logger.warning('Nenhum arquivo CSV encontrado na pasta input/')
         return pd.DataFrame()
    dataframes = []
    
    for nome_arquivo in arquivos:
        df = pd.read_csv(os.path.join(input_dir, nome_arquivo))
        df['arquivo_origem'] = nome_arquivo
        dataframes.append(df)
        
        logger.info(f'Arquivo lido: {nome_arquivo} — {len(df)} linhas')
        
    return pd.concat(dataframes)
