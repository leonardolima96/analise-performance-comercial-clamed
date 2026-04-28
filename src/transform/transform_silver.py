import pandas as pd
from src.extract.extract_data import extract_data

def transform_silver():
    fato, produto, filial = extract_data()


    # Padronizar de colunas
    fato.columns = fato.columns.str.lower().str.strip().str.replace(" ", "_")
    produto.columns = produto.columns.str.lower().str.strip().str.replace(" ", "_")
    filial.columns = filial.columns.str.lower().str.strip().str.replace(" ", "_")

    # Padronizar texto
    filial["brick"] = filial["brick"].str.strip().str.lower()
    filial["regiao"] = filial["regiao"].str.strip().str.lower()
    filial["cluster"] = filial["cluster"].str.strip().str.lower()
    
    fato["receita"] = (
        fato["receita"]
        .astype(str)
        .str.replace(".", "", regex=False)
        .str.replace(",", ".", regex=False)
    )


    # Ajustar tipos
    fato["data"] = pd.to_datetime(fato["data"])
    fato["produto_id"] = fato["produto_id"].astype(str)
    fato["filial_id"] = fato["filial_id"].astype(str)

    produto["produto_id"] = produto["produto_id"].astype(str)

    filial["filial_id"] = filial["filial_id"].astype(str)
    
    fato["volume"] = pd.to_numeric(fato["volume"], errors="coerce")
    fato["receita"] = pd.to_numeric(fato["receita"], errors="coerce")

    # Remover nulos
    fato["volume"] = fato["volume"].fillna(0)
    fato["receita"] = fato["receita"].fillna(0)
    


    # Remover duplicatas
    fato = fato.drop_duplicates()
    produto = produto.drop_duplicates()
    filial = filial.drop_duplicates()

    fato = fato.dropna(subset=["produto_id", "filial_id"])

    # Salvar na Silver
    fato.to_csv("data/silver/fato_vendas.csv", index=False)
    produto.to_csv("data/silver/dim_produto.csv", index=False)
    filial.to_csv("data/silver/dim_filial.csv", index=False)

    return fato, produto, filial

if __name__ == "__main__":
    fato, produto, filial = transform_silver()
    print(fato.dtypes)