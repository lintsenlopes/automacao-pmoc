# Automação de manutenções preventivas (PMOC)

Projeto em Python que lê planilhas de manutenções preventivas e químicas de condensadoras de ar, filtra por período e gera um relatório em Excel. Foi pensado para apoiar o controle das manutenções do PMOC em hospitais e UPAs.

## Tecnologias utilizadas
- Python
- pandas
- openpyxl

## Como rodar
1. Instale as bibliotecas: `pip install pandas openpyxl`
2. Coloque a planilha `manutencao-hospital.xlsx` na mesma pasta do código
3. Execute: `py manutencao-hospital.py`
4. O programa gera o arquivo `relatorio-higienizacoes.xlsx` com uma aba de preventivas e outra de químicas

## Status
Em desenvolvimento. O sistema já:
- lê a planilha de manutenções;
- indica quais e quantas máquinas passaram por higienização química e preventiva;
- filtra as manutenções por dia e períodos;
- gera um relatório em Excel com uma aba para cada tipo de higienização.

Próximo passo: relatório de máquinas pendentes e validação das datas digitadas.

## Observação
Todos os dados da planilha são fictícios e não representam nenhum cliente real.