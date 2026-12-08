# Módulo com as classes para análise
import pandas as pd
import numpy as np

class AnalisadorDados:
    def __init__(self,pasta_saida):
        self.pasta_saida = pasta_saida

    def carregar_csv(self, caminho_arquivo):
        return pd.read_csv(caminho_arquivo)

    def exportar_csv(self, df, nome_arquivo):
        file_path = f"{self.pasta_saida}/{nome_arquivo}"

        try:
            # Tenta realizar o salvamento do arquivo
            df.to_csv(file_path, encoding="utf-8", index=False)
        except Exception as erro:
            print(f"Erro: {erro}")
            return False

        return True


    def remover_outliers_iqr(self, df, coluna, minimo_valido=0):
        df_resultado = df.copy()

        q1 = df_resultado[coluna].quantile(0.25)
        q3 = df_resultado[coluna].quantile(0.75)
        iqr = q3 - q1

        limite_inferior = q1 - 1.5 * iqr
        limite_superior = q3 + 1.5 * iqr

        if minimo_valido is not None:
            limite_inferior = max(limite_inferior, minimo_valido)

        condicao_outlier = (df_resultado[coluna] < limite_inferior) | (df_resultado[coluna] > limite_superior)
        df_resultado.loc[condicao_outlier, coluna] = np.nan

        return df_resultado

class AnalisadorSupermercado(AnalisadorDados):
    def __init__(self, caminho_produtos, caminho_vendas, pasta_saida): 
        super().__init__(pasta_saida)
        self.df_produtos = self.carregar_csv(caminho_produtos)
        self.df_vendas = self.carregar_csv(caminho_vendas)

    def limpar_produtos(self):
        
        df_sem_outliers = self.remover_outliers_iqr(self.df_produtos, coluna="preco_unitario", minimo_valido=0)
        
        # Calcula mediada da categoria de cada item
        medianas = df_sem_outliers.groupby("categoria")['preco_unitario'].transform('median')
        df_sem_outliers["preco_unitario"].fillna(medianas)

        return df_sem_outliers

    def limpar_vendas(self):
        
        df_sem_outliers = self.remover_outliers_iqr(self.df_vendas, coluna="quantidade", minimo_valido=0)
        
        # Calcula mediada da categoria de cada item
        medianas = df_sem_outliers["quantidade"].median()
        df_sem_outliers["quantidade"].fillna(medianas)

        return df_sem_outliers

    def receita_categoria(self):

        df_completa = self.df_vendas.merge(self.df_produtos, on="product_id")

        df_completa['faturamento'] = df_completa['quantidade'] * df_completa['preco_unitario']

        faturamento_categoria = df_completa.groupby("categoria")['faturamento'].sum()

        return faturamento_categoria





