import os 
import logging
from config import OUTPUT_DIR
import pandas as pd


logger = logging.getLogger(__name__)


def load(df):
    
    try:
        if df.empty:
            return None
        
        # Cria a pasta caso não tenha
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        
        # Cria o caminho onde será salvo o CSV
        caminho_vendedor = os.path.join(OUTPUT_DIR, 'resumo_por_vendedor.csv')
        caminho_categoria = os.path.join(OUTPUT_DIR, 'resumo_por_categoria.csv')
        caminho_regiao = os.path.join(OUTPUT_DIR, 'resumo_por_regiao.csv')
        
        resumo_vendedor = df[df['status'] == 'Concluido'].groupby('vendedor').agg(
        total_vendas=('id_venda', 'count'),
        valor_total=('valor_total', 'sum')
        ).reset_index()
        
        resumo_vendedor.to_csv(caminho_vendedor, index=False, encoding='utf-8-sig')
        logger.info(f'Arquivo salvo em: {caminho_vendedor}')

        
        resumo_categoria = df.groupby('categoria').agg(
            total_vendas=('id_venda', 'count'),
            valor_total=('valor_total' , 'sum')
        ).reset_index()
        
        resumo_categoria.to_csv(caminho_categoria, index=False, encoding='utf-8-sig')
        logger.info(f'Arquivo salvo em: {caminho_categoria}')
        
        
        resumo_regiao = df.groupby('regiao').agg(
            total_vendas=('id_venda', 'count'),
            valor_total=('valor_total' , 'sum')
        ).reset_index()
        
        resumo_regiao.to_csv(caminho_regiao, index=False, encoding='utf-8-sig')
        logger.info(f'Arquivo salvo em: {caminho_regiao}')
        
    
    except Exception as e:
        logger.warning(f"Erro ao tentar salvar o arquivo: {e}" )