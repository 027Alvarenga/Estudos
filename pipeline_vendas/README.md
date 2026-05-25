# Projeto de Vendas
Projeto prático recebendo 3 planilhas simples e fazendo todo processo de ETL, tratando os dados de forma a gerar valor.

## Arquitetura

```

Arquivos estáticos

        │
        ▼

    [ EXTRACT ]

    Leituras de múltiplos arquivos CSV.
    Consolidação em um único DataFrame
    Rastreabiilidade por arquivos de origem

        │
        ▼
    [ TRANSFORM ]
    CSV → DataFrane pandas
    Remoção de registros com campos obrigatórios nulos
    Conversão e validação de tipos de dados
    Remoção de duplicatas
    Filtragem por status válidos
    Criaçaõ da coluna valor_total (quantidade x preço unitário)
        │
        ▼
    [ LOAD ]   
    DataFrame → 3 CSVs consolitdades
    resumo_por_vendedor.csv
    resumo_por_categoria.csv
    resumo_por_regiao.csv

```

---

## Tecnologias Utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3.10+ | Linguagem principal |
| Pandas | Transformação e estruturação dos dados |
| Logging | Rastreabilidade de cada etapa do pipeline |
| OS | Manipulação de diretórios e caminhos de arquivo |

---

## Estrutura do Projeto

```
```
lista_de_espera/
├── config.py        # Parâmetros centralizados — Diretórios iniciais e de destino, status e colunas obrigatórias
├── extract.py       # Leitura dos arquivos em CSV
├── transform.py     # Tratativa de erros e adição de colunas
├── load.py          # Exportação para CSV particionado de vendas por vendedor, região e categoria.
├── pipeline.py      # Orquestração do fluxo ETL completo
├── output/          # CSVs gerados
└── README.md
``

---

## Como Executar

### Pré-requisitos

- Python 3.10+
- Bibliotecas: `pandas`

### 1. Clone o repositório
```bash
git clone https://github.com/seu-usuario/pipeline-vendas.git
cd pipeline-vendas
```
 
### 2. Instale as dependências
```bash
pip install pandas
```
 
### 3. Adicione os arquivos de entrada
Coloque os arquivos CSV na pasta `input/` seguindo o padrão de colunas:
```
id_venda, data_venda, vendedor, produto, categoria,
quantidade, preco_unitario, regiao, status
```
 
### 4. Execute o pipeline
```bash
python pipeline.py
```
 
---
 
## Exemplo de Output
 
**resumo_por_vendedor.csv**
 
| vendedor | total_vendas | valor_total |
|---|---|---|
| Ana Souza | 12 | 45.750,00 |
| Carlos Silva | 10 | 38.200,00 |
| Juliana Costa | 9 | 32.100,00 |
 
**resumo_por_categoria.csv**
 
| categoria | total_vendas | valor_total |
|---|---|---|
| Informatica | 22 | 67.300,00 |
| Eletronicos | 8 | 29.400,00 |
| Moveis | 6 | 12.850,00 |
 
---
 
## Exemplos de Logs
 
```
2026-05-23 14:22:46 - INFO - Início do Processo de ETL
2026-05-23 14:22:46 - INFO - Processo de Extração
2026-05-23 14:22:46 - INFO - Arquivo lido: vendas_2026-05-19.csv — 15 linhas
2026-05-23 14:22:46 - INFO - Arquivo lido: vendas_2026-05-20.csv — 15 linhas
2026-05-23 14:22:46 - INFO - Arquivo lido: vendas_2026-05-21.csv — 15 linhas
2026-05-23 14:22:46 - INFO - Processo de Transformação
2026-05-23 14:22:46 - INFO - Linhas após remover nulos: 41
2026-05-23 14:22:46 - INFO - Linhas após remover duplicatas: 40
2026-05-23 14:22:46 - INFO - Linhas após filtrar status: 40
2026-05-23 14:22:46 - INFO - Processo de Carregamento de Dados
2026-05-23 14:22:46 - INFO - Arquivo salvo em: output/resumo_por_vendedor.csv
2026-05-23 14:22:46 - INFO - Arquivo salvo em: output/resumo_por_categoria.csv
2026-05-23 14:22:46 - INFO - Arquivo salvo em: output/resumo_por_regiao.csv
```
 
---
 
## Próximos Passos
 
- [ ] Agendamento automático com Apache Airflow
- [ ] Containerização com Docker
- [ ] Validação de schema dos arquivos de entrada com Great Expectations
- [ ] Dashboard de visualização com Streamlit
---
 
## Autor
 
Desenvolvido como projeto prático de Engenharia de Dados.