import os

INPUT_DIR = os.path.join(os.path.dirname(__file__), 'input')


OUTPUT_DIR = os.path.join(os.path.dirname(__file__), 'output')

STATUS = ['Concluido', 'Pendente', 'Cancelado']


COLUNAS_OBRIGATORIAS = ['vendedor', 'produto', 'quantidade', 'preco_unitario' ]