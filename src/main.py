import pandas as pd
import os


geral = pd.read_csv("src/data/eleitores_geral.csv", sep=',', encoding='UTF-8',dtype={'TITULO_ELE': str})

relacao_antiga =  pd.read_csv("src/data/eleitores.csv", sep=',', encoding='UTF-8',dtype={'TITULO_ELE': str})

# Eleitores que estão na relacao_antiga e não estão na geral
eleitores_faltantes = relacao_antiga[~relacao_antiga['TITULO_ELE'].isin(geral['TITULO_ELE'])]

# eleitores chamados
eleitores_chamados = geral[geral['TITULO_ELE'].isin(relacao_antiga['TITULO_ELE'])]

titulo_n_encontrado = eleitores_faltantes['TITULO_ELE']
titlulos_txt = ", ".join(f"'{titulo}'" for titulo in titulo_n_encontrado)

verificacao = eleitores_chamados[['POSSUI_FOTO', 'POSSUI_ASSINATURA', 'POSSUI_DIGITAL']].eq(0).all(axis=1).map({True: "Não", False: "Sim"})

eleitores_chamados.insert(5, "CADASTROU_BIO", verificacao)

if not os.path.exists('src/data_final'):
    os.makedirs('src/data_final')
    
eleitores_chamados.to_csv("src/data_final/verificação Biometria 1ª zona.csv", encoding="UTF-8", sep=",", index=False)

eleitores_faltantes.to_csv("src/data_final/eleitores não encontrado 1ª zona.csv", encoding="UTF-8", sep=",", index=False)

print(titlulos_txt)