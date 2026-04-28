import pandas as pd
import os

def extract_data():
    base_path = os.path.join("data", "bronze")

    fato = pd.read_csv(os.path.join(base_path, "fato_vendas.csv"))
    produto = pd.read_csv(os.path.join(base_path, "dim_produto.csv"))
    filial = pd.read_csv(os.path.join(base_path, "dim_filial.csv"))

    return fato, produto, filial

if __name__ == "__main__":
    fato, produto, filial = extract_data()

    print("FATO: ")
    print(fato.head())

    print("\n\nPRODUTO: ")
    print(produto.head())

    print("\n\nFILIAL: ")
    print(filial.head())

