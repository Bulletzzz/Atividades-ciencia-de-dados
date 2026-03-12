import pandas as pd

# EXERCÍCIO 1 — Carregamento e inspeção do dataset

df = pd.read_json("vendas_ecommerce.json")

print("Primeiras 5 linhas:")
print(df.head())

print("\nTipos de dados:")
print(df.dtypes)

print("\nResumo estatístico:")
print(df.describe())


print("\nValores nulos:")
print(df.isnull().sum())

# EXERCÍCIO 2


df["valor_final"] = df["quantidade"] * df["preco_unitario"] * (1 - df["desconto_pct"] / 100)

df["valor_final"] = df["valor_final"].round(2)


print("\nTabela com valor final:")
print(df[["produto", "quantidade", "preco_unitario", "desconto_pct", "valor_final"]])

# EXERCÍCIO 3

print("\nPedidos devolvidos:")
print(df[df["devolvido"] == True][["cliente", "produto", "valor_final"]])

print("\nEletrônicos com avaliação 5:")
print(df[(df["categoria"] == "Eletrônicos") & (df["avaliacao"] == 5)])

print("\nDesconto >15% e valor_final >300:")
print(df[(df["desconto_pct"] > 15) & (df["valor_final"] > 300)])

print("\nPedido de maior valor:")
print(df.loc[df["valor_final"].idxmax()])

print("\nPedidos do estado SP:")
print(df[df["estado"] == "SP"].shape[0])


# EXERCÍCIO 4

print("\nReceita por categoria:")
print(df.groupby("categoria")["valor_final"].sum().sort_values(ascending=False))

print("\nAvaliação média por pagamento:")
print(df.groupby("metodo_pagamento")["avaliacao"].mean())

print("\nPedidos por estado:")
print(df.groupby("estado")["id"].count())

print("\nMédia de idade por categoria:")
print(df.groupby("categoria")["idade"].mean())

print("\nTicket médio por categoria:")
print(df.groupby("categoria")["valor_final"].mean())


# EXERCÍCIO 5 


df["data"] = pd.to_datetime(df["data"])

df["mes"] = df["data"].dt.month

print("\nTotal de vendas por mês:")
print(df.groupby("mes")["valor_final"].sum())

print("\nTicket médio por mês:")
print(df.groupby("mes")["valor_final"].mean())

print("\nMês com mais pedidos:")
print(df["mes"].value_counts().idxmax())