from src.transform.transform_silver import transform_silver
import os

def transform_gold():
    print("Iniciando Gold")

    fato, produto, filial = transform_silver()

    print("Silver OK")

    df = fato.merge(produto, on="produto_id", how="left")

    print("Join Produto OK")
    df = df.merge(filial, on="filial_id", how="left")

    print("Join Filial OK")

    df["mes"] = df["data"].dt.to_period("M").astype(str)

    df_grouped = df.groupby(
        ["mes", "empresa", "brick", "categoria"]
    ).agg({
        "volume": "sum",
        "receita": "sum"
    }).reset_index()


    total = df_grouped.groupby(
        ["mes", "brick"]
    )["receita"].transform("sum")

    df_grouped["market_share"] = df_grouped["receita"]/total

    df_grouped = df_grouped.sort_values(by=["empresa", "brick", "mes"])

    df_grouped["receita_mes_anterior"] = df_grouped.groupby(
        ["empresa", "brick"]
    )["receita"].shift(1)

    df_grouped["crescimento_mom"] = (
        (df_grouped["receita"] - df_grouped["receita_mes_anterior"])/ df_grouped["receita_mes_anterior"]
    )


    BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

    output_dir = os.path.join(BASE_DIR, "data", "gold")
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "vendas_analitico.csv")

    df_grouped.to_csv(output_path, index=False)

    print(f"Arquivo salvo em: {output_path}")


    return df_grouped


if __name__ == "__main__":
    df = transform_gold()
    print(df.head())