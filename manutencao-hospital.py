import pandas as pd

tabela = pd.read_excel("manutencao-hospital.xlsx", header = 1) 

print("\n-------CONTROLE DE PMOC-------\n")

def determina_periodo():
    print("Indique o período das higienizações que deseja filtrar\n")
    inicio = input("\nData inicial [YYYY-MM-DD]: ")
    fim = input("\nData final [YYYY-MM-DD]: ")

    return inicio, fim

inicio, fim = determina_periodo()

def filtra_higienizacoes(tabela, inicio, fim):

    prev_periodo = (tabela["data_preventiva"] >= inicio) & (tabela["data_preventiva"] <= fim) 
    quim_periodo = (tabela["data_quimica"] >= inicio) & (tabela["data_quimica"] <= fim)
    return prev_periodo, quim_periodo

prev_periodo, quim_periodo = filtra_higienizacoes(tabela, inicio, fim)

print(f"\nPreventivas no período de {inicio} a {fim}\n")
print(tabela[prev_periodo][["tag", "ambiente", "data_preventiva"]])

print(f"\nQuímicas no período de {inicio} a {fim}\n")
print(tabela[quim_periodo][["tag", "ambiente", "data_quimica"]])

def gera_relatorio(tabela, prev_periodo, quim_periodo):
    with pd.ExcelWriter("relatorio-higienizacoes.xlsx") as writer:

        tabela["data_preventiva"] = tabela["data_preventiva"].dt.date
        tabela["data_quimica"] = tabela["data_quimica"].dt.date 
        
        tabela[prev_periodo].to_excel(writer, sheet_name="Higienizações preventivas", columns=["tag", "ambiente", "data_preventiva"], index=False, header=True)

        tabela[quim_periodo].to_excel(writer, sheet_name="Higienizações químicas", columns=["tag", "ambiente", "data_quimica"], index=False, header=True)

gera_relatorio(tabela, prev_periodo, quim_periodo)        