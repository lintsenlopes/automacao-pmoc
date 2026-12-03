# Automação de manutenções preventivas de condensadoras de ar em hospitais

Projeto estruturado na linguagem Python que lê uma planilha de manutenções preventivas e químicas de condensadoras de ar e, futuramente, realizará relatórios automaticamente.

## Tecnologias utilizadas
- Python
- pandas
- openpyxl

## Como rodar
1. Instale as bibliotecas: `pip install pandas openpyxl`
2. Coloque a planilha `manutencao-hospital.xlsx` na mesma pasta do código
3. Execute: `py manutencao-hospital.py`

## Status
Em desenvolvimento. O sistema já:
- lê a planilha de manutenções;
- indica quais e quantas máquinas passaram por higienização química e preventiva;
- filtra as manutenções por dia e períodos;
- gera um relatório em Excel com uma aba para cada tipo de higienização.

Próximo passo: transformar a leitura de período e geração de relatórios em funções.

## Observação
Todos os dados da planilha são fictícios.