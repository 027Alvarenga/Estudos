import pandas as pd
from config import COLUNAS_OBRIGATORIAS
from datetime import datetime
from config import STATUS
import logging

logger = logging.getLogger(__name__)

def transform(df):
    df = df.dropna(subset=COLUNAS_OBRIGATORIAS)
    df['quantidade'] = pd.to_numeric(df['quantidade'], errors='coerce')
    
    df = df.dropna(subset=['quantidade'])
    
    logger.info(f'Linhas após remover nulos: {len(df)}')
    
    df = df.drop_duplicates()
    
    logger.info(f'Linhas após remover duplicatas: {len(df)}')
    
    df = df[df['status'].isin(STATUS)]
    
    logger.info(f'Linhas após filtrar status: {len(df)}')
    
    df['valor_total'] = df['quantidade'] * df['preco_unitario']
    
    df['data_processamento'] = datetime.now()
    
    return df
    
    
    