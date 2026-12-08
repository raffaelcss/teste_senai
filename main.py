from src import analisador

obj_analisador = analisador.AnalisadorSupermercado(
    caminho_produtos="dados/produtos.csv",
    caminho_vendas="dados/vendas.csv",
    pasta_saida="relatorios/"
    )

# 1. Limpar a base de dados
df_produtos_limpo = obj_analisador.limpar_produtos()
df_vendas_limpo = obj_analisador.limpar_vendas()

# 2. Atualizar os dfs do objeto

obj_analisador.df_produtos = df_produtos_limpo
obj_analisador.df_vendas = df_vendas_limpo

# 3. Gerar relatório

relatorio = obj_analisador.receita_categoria()

obj_analisador.exportar_csv(relatorio, "relatorio.csv")

