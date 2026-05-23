# 🏫 Pipeline ETL — Lista de Espera Escolar de Linhares/ES

Pipeline de dados automatizado que coleta, transforma e armazena o quantitativo de estudantes em lista de espera nas unidades escolares do município de Linhares/ES, segmentado por unidade e ano de escolaridade.

---

## 🏗️ Arquitetura

```
API Pública — linhares.sisp.com.br
        │
        ▼
   [ EXTRACT ]
   Requisições HTTP para cada combinação
   de unidade escolar × ano de escolaridade
   Filtro: apenas situação "Cadastro de Reserva"
   Tratamento de timeout e falhas por requisição
        │
        ▼
  [ TRANSFORM ]
   JSON bruto → DataFrame pandas
   Remoção de combinações sem lista de espera
   Ordenação pedagógica por ano de escolaridade
   Adição de timestamp de coleta
        │
        ▼
    [ LOAD ]
   DataFrame → CSV local particionado por data
   output/lista_espera_YYYY-MM-DD.csv
```

**Cobertura:** 133 unidades escolares × 14 anos de escolaridade = 1.862 combinações por execução

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3.10+ | Linguagem principal |
| Requests | Consumo da API REST via HTTP |
| Pandas | Transformação e estruturação dos dados |
| Logging | Rastreabilidade de cada etapa do pipeline |

---

## 📦 Estrutura do Projeto

```
lista_de_espera/
├── config.py        # Parâmetros centralizados — unidades, anos e URL base
├── extract.py       # Consulta à API com tratamento de falhas
├── transform.py     # Normalização e ordenação dos dados
├── load.py          # Exportação para CSV particionado por data
├── pipeline.py      # Orquestração do fluxo ETL completo
├── output/          # CSVs gerados (não versionado)
└── README.md
```

---

## ⚙️ Como Executar

### Pré-requisitos
- Python 3.10+
- Acesso à internet para consultar a API pública de Linhares

### 1. Clone o repositório
```bash
git clone https://github.com/seu-usuario/lista-espera-escolar.git
cd lista-espera-escolar
```

### 2. Instale as dependências
```bash
pip install requests pandas python-dotenv
```

### 3. Execute o pipeline
```bash
python pipeline.py
```

O pipeline irá:
- Consultar todas as 1.862 combinações de unidade × ano de escolaridade
- Filtrar apenas estudantes com situação **Cadastro de Reserva**
- Gerar um CSV na pasta `output/` com o nome `lista_espera_YYYY-MM-DD.csv`
- Registrar logs com timestamp em cada etapa

---

## 📊 Exemplo de Output

| unidade_id | nome_unidade | ano_de_escolaridade_id | nome_ano | total_espera | data_coleta |
|---|---|---|---|---|---|
| 24 | EMEFM MARÍLIA DE REZENDE | 116 | 5º ANO | 47 | 2026-05-19 |
| 22 | EMEF SAMUEL BATISTA CRUZ | 113 | 2º ANO | 31 | 2026-05-19 |
| 10 | EMEF JERÔNIMO MONTEIRO | 114 | 3º ANO | 28 | 2026-05-19 |

---

## 📋 Exemplo de Log

```
2026-05-19 22:37:25 - INFO - Início do processo ETL - Extração dos Dados
2026-05-19 22:37:26 - INFO - Consulta Realizada com sucesso: EMEF ADELSON DEL SANTO /1 ANO - Status 200
2026-05-19 22:37:26 - INFO - Consulta Realizada com sucesso: EMEF ADELSON DEL SANTO /2 ANOS - Status 200
2026-05-19 22:37:27 - WARNING - Falha na consulta: EMEF ANGELO RECLA /9º ANO - Status 404
2026-05-19 22:38:10 - INFO - 87 combinações com lista de espera encontradas
2026-05-19 22:38:10 - INFO - Arquivo salvo em: output/lista_espera_2026-05-19.csv
```

---

## 🚀 Próximos Passos

- [ ] Agendamento automático com Apache Airflow
- [ ] Containerização com Docker
- [ ] Envio de alertas por e-mail quando lista ultrapassar threshold
- [ ] Dashboard de visualização com Streamlit ou Metabase

---

## 👨‍💻 Autor

Desenvolvido como projeto prático de Engenharia de Dados.