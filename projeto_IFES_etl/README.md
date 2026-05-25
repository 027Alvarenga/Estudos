## Projeto dados reais do IFES de 2022 e 2023

Este projeto prático realiza o processo de ETL com as planilhas de dados reais do GOV de Alunos Beneficiados da Assistência Estudantil. A extração dos dados levará a transformação realizando as devidas tratativas e fazendo as comparações de um ano para o outro, informando também em uma tabela separada quais os campus que possui mais estudantes beneficiados da asisistência estudantil.

---

# Arquitetura do Projeto

CSV RAW
Colunas -> Tipo de Auxílio (str), Nível (str: Técnico ou graduação) e Campus (nome: str e quantitativo de alunos: int)
   ↓
Extract
   ↓
Transform
   ↓
Load
   ↓
SQLite / CSV Final

