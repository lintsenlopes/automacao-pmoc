# Importa a biblioteca Pandas. Essa biblioteca e utilizada para excel, csv
import pandas as pd
# Guarda a leitura do documento em uma variavel
tabela = pd.read_excel("manutencao-hospital.xlsx", header = 1) # O header mostra que o título não é a linha 0, e sim a linha 1

maq_total= len(tabela)

# Verifica higienizações preventivas

print("-------- HIGIENIZAÇÕES PREVENTIVAS --------")
prev_feita = tabela.dropna(subset = ["data_preventiva"])

maq_feitas_prev = len(prev_feita)
maq_faltam_prev = maq_total - maq_feitas_prev

print("Número de máq. sem preventiva:\n", maq_faltam_prev)
print("\nNúmero de máq. com preventiva:\n", maq_feitas_prev)

print(prev_feita[["tag", "ambiente", "data_preventiva"]])

# Verifica higienizações químicas

print("-------- HIGIENIZAÇÕES QUÍMICAS --------")
quim_feita = tabela.dropna(subset = ["data_quimica"])

maq_feitas_quim = len(quim_feita)
maq_faltam_quim = maq_total - maq_feitas_quim

print("Número de máq. sem química:\n", maq_faltam_quim)
print("\nNúmero de máq. com química:\n", maq_feitas_quim)

print(quim_feita[["tag", "ambiente", "data_quimica"]])

print("-------- FILTROS --------")
print("Máquinas higienizadas no dia 04/11/2026\n")
filtro = (tabela["data_preventiva"] == "2026-11-04") | (tabela["data_quimica"] == "2026-11-04")
print(tabela[filtro][["tag", "ambiente", "data_preventiva", "data_quimica"]])

print("\nMáquinas higienizadas por período [04/11/2026 a 15/11/2026]\n")

inicio = "2026-11-04"
fim = "2026-11-15"

#Uso & pois as datas devem cumprir as duas condições
prev_periodo = (tabela["data_preventiva"] >= inicio) & (tabela["data_preventiva"] <= fim) 
quim_periodo = (tabela["data_quimica"] >= inicio) & (tabela["data_quimica"] <= fim)
filtro = prev_periodo | quim_periodo

print(tabela[filtro][["tag", "ambiente", "data_preventiva", "data_quimica"]])

# Transforma as colunas de preventiva e quimica em datas abreviadas: AAAA-MM-DD
tabela["data_preventiva"] = tabela["data_preventiva"].dt.date 
tabela["data_quimica"] = tabela["data_quimica"].dt.date 

# Gera o relatório em excel
#"relatorio-higienizacoes.xlsx", sheet_name="RELATÓRIO DE HIGIENIZAÇÕES", index=False, header=True)
with pd.ExcelWriter("relatorio-higienizacoes.xlsx") as writer:

    tabela[prev_periodo].to_excel(writer, sheet_name="Higienizações preventivas", columns=["tag", "ambiente", "data_preventiva"], index=False, header=True)

    tabela[quim_periodo].to_excel(writer, sheet_name="Higienizações químicas", columns=["tag", "ambiente", "data_quimica"], index=False, header=True)