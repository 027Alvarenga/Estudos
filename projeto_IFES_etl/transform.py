def transform(dados):
    for ano in dados:
         if "3 - Campus" in dados[ano].columns:
            dados[ano] = dados[ano].drop("3 - Campus", axis=1)
    
    # Remove colunas Unnamed
         dados[ano] = dados[ano].loc[:, ~dados[ano].columns.str.contains('^Unnamed')]
        
        # Transpõe: municípios viram linhas
         dados[ano] = dados[ano].T
    return dados