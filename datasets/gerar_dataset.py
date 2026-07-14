"""
Gera o dataset sintético vendas_ecommerce.csv usado pelo dashboard.
Execute: python datasets/gerar_dataset.py
"""
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

np.random.seed(42)

N = 3000

categorias_produtos = {
    "Eletrônicos": ["Smartphone X10", "Notebook Pro 15", "Fone Bluetooth", "Smartwatch Fit",
                     "Tablet 10\"", "Caixa de Som Portátil", "Monitor 24\"", "Teclado Mecânico"],
    "Moda": ["Camiseta Basic", "Calça Jeans", "Tênis Esportivo", "Jaqueta Corta-Vento",
             "Vestido Casual", "Boné Aba Reta", "Mochila Urbana"],
    "Casa": ["Air Fryer 5L", "Liquidificador", "Jogo de Panelas", "Aspirador Robô",
             "Luminária LED", "Organizador Multiuso"],
    "Beleza": ["Perfume 100ml", "Kit Skincare", "Secador de Cabelo", "Chapinha Profissional"],
    "Esporte": ["Bicicleta Aro 29", "Kit Halteres", "Tênis de Corrida", "Garrafa Térmica"],
    "Livros": ["Romance Best-seller", "Livro Técnico TI", "HQ Coleção", "Biografia"],
}

regioes_estados = {
    "Sudeste": ["SP", "RJ", "MG", "ES"],
    "Sul": ["PR", "SC", "RS"],
    "Nordeste": ["BA", "PE", "CE", "MA"],
    "Centro-Oeste": ["GO", "MT", "MS", "DF"],
    "Norte": ["AM", "PA", "TO"],
}

cidades_por_estado = {
    "SP": ["São Paulo", "Campinas", "Santos"], "RJ": ["Rio de Janeiro", "Niterói"],
    "MG": ["Belo Horizonte", "Uberlândia"], "ES": ["Vitória"],
    "PR": ["Curitiba", "Londrina"], "SC": ["Florianópolis", "Joinville"], "RS": ["Porto Alegre", "Caxias do Sul"],
    "BA": ["Salvador", "Feira de Santana"], "PE": ["Recife", "Paulista"], "CE": ["Fortaleza"], "MA": ["São Luís"],
    "GO": ["Goiânia"], "MT": ["Cuiabá"], "MS": ["Campo Grande"], "DF": ["Brasília"],
    "AM": ["Manaus"], "PA": ["Belém"], "TO": ["Palmas"],
}

canais_venda = ["Site Próprio", "Marketplace", "Aplicativo", "Loja Física"]
formas_pagamento = ["Cartão de Crédito", "Pix", "Boleto", "Cartão de Débito"]
nomes = ["Ana", "Bruno", "Carla", "Diego", "Elisa", "Fábio", "Giovana", "Hugo",
         "Isabela", "João", "Karina", "Lucas", "Mariana", "Nelson", "Otávio",
         "Patrícia", "Rafael", "Sofia", "Tiago", "Vitória"]
sobrenomes = ["Silva", "Souza", "Costa", "Oliveira", "Pereira", "Almeida", "Ferreira",
              "Lima", "Gomes", "Ribeiro", "Carvalho", "Barbosa"]

precos_base = {
    "Smartphone X10": 1899.90, "Notebook Pro 15": 3799.00, "Fone Bluetooth": 149.90,
    "Smartwatch Fit": 349.90, "Tablet 10\"": 999.00, "Caixa de Som Portátil": 199.90,
    "Monitor 24\"": 749.00, "Teclado Mecânico": 259.90, "Camiseta Basic": 49.90,
    "Calça Jeans": 129.90, "Tênis Esportivo": 219.90, "Jaqueta Corta-Vento": 179.90,
    "Vestido Casual": 99.90, "Boné Aba Reta": 39.90, "Mochila Urbana": 159.90,
    "Air Fryer 5L": 379.00, "Liquidificador": 149.00, "Jogo de Panelas": 299.00,
    "Aspirador Robô": 899.00, "Luminária LED": 89.90, "Organizador Multiuso": 59.90,
    "Perfume 100ml": 189.90, "Kit Skincare": 139.90, "Secador de Cabelo": 129.90,
    "Chapinha Profissional": 179.90, "Bicicleta Aro 29": 1299.00, "Kit Halteres": 249.00,
    "Tênis de Corrida": 289.90, "Garrafa Térmica": 69.90, "Romance Best-seller": 44.90,
    "Livro Técnico TI": 89.90, "HQ Coleção": 39.90, "Biografia": 54.90,
}

start_date = datetime(2025, 1, 1)
end_date = datetime(2026, 6, 30)
dias_totais = (end_date - start_date).days

rows = []
for i in range(1, N + 1):
    categoria = np.random.choice(list(categorias_produtos.keys()), p=[0.28, 0.22, 0.18, 0.12, 0.12, 0.08])
    produto = np.random.choice(categorias_produtos[categoria])
    regiao = np.random.choice(list(regioes_estados.keys()), p=[0.42, 0.22, 0.18, 0.11, 0.07])
    estado = np.random.choice(regioes_estados[regiao])
    cidade = np.random.choice(cidades_por_estado[estado])

    # sazonalidade leve: mais vendas no fim de ano e maio (dia das mães)
    dia_offset = np.random.randint(0, dias_totais)
    data_venda = start_date + timedelta(days=dia_offset)
    boost = 1.0
    if data_venda.month in (11, 12):
        boost = 1.4
    elif data_venda.month == 5:
        boost = 1.2

    quantidade = np.random.choice([1, 1, 1, 2, 2, 3], p=[0.45, 0.2, 0.15, 0.1, 0.06, 0.04])
    preco_unitario = round(precos_base[produto] * np.random.uniform(0.92, 1.08), 2)
    valor_total = round(preco_unitario * quantidade * boost, 2)

    cliente = f"{np.random.choice(nomes)} {np.random.choice(sobrenomes)}"
    idade = int(np.random.normal(34, 10))
    idade = max(18, min(70, idade))
    genero = np.random.choice(["Feminino", "Masculino"])

    canal = np.random.choice(canais_venda, p=[0.35, 0.35, 0.2, 0.1])
    pagamento = np.random.choice(formas_pagamento, p=[0.45, 0.35, 0.1, 0.1])
    satisfacao = round(np.clip(np.random.normal(4.2, 0.7), 1, 5), 1)
    frete = round(np.random.uniform(0, 39.9) if canal != "Loja Física" else 0, 2)
    dias_entrega = int(np.random.randint(2, 15)) if canal != "Loja Física" else 0

    rows.append([
        i, data_venda.strftime("%Y-%m-%d"), cliente, idade, genero, regiao, estado, cidade,
        categoria, produto, quantidade, preco_unitario, valor_total, canal, pagamento,
        satisfacao, frete, dias_entrega
    ])

df = pd.DataFrame(rows, columns=[
    "ID_Venda", "Data_Venda", "Cliente", "Idade_Cliente", "Genero", "Regiao", "Estado", "Cidade",
    "Categoria", "Produto", "Quantidade", "Preco_Unitario", "Valor_Total", "Canal_Venda",
    "Forma_Pagamento", "Satisfacao_Cliente", "Frete", "Dias_Entrega"
])

df = df.sort_values("Data_Venda").reset_index(drop=True)
df.to_csv("datasets/vendas_ecommerce.csv", index=False, encoding="utf-8-sig")
print(f"Dataset gerado com {len(df)} linhas em datasets/vendas_ecommerce.csv")
