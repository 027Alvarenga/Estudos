from extract import extract
from config import RAW_DIR


dados = extract(RAW_DIR)

print(dados.keys())
print(dados['2022'].shape)
print(dados['2023'].shape)
