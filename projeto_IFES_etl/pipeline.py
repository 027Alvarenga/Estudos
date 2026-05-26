from extract import extract
from config import RAW_DIR
from transform import transform


dados = extract(RAW_DIR)

print("=== COLUNAS 2022 ===")
for col in dados['2022'].columns:
    print(f"'{col}'")

print("\n=== COLUNAS 2023 ===")
for col in dados['2023'].columns:
    print(f"'{col}'")
    
    
print(dados['2022'].head())
