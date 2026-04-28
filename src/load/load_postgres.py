import pandas as pd
from src.database.connection import get_engine
import os

def load_to_postgres():
    engine = get_engine()
    
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    path = os.path.join(base_dir, 'data', 'gold', 'vendas_analitico.csv')
    
    df = pd.read_csv(path)
    
    print("Carregando CSV...")
    print(df.head())
    print(df.shape)
    
    df.to_sql(
        "vendas_analitico",
        engine,
        if_exists="replace",
        index=False
    )
    
    print("Dados carregados no PostgreSQL")
    
if __name__ =="__main__":
    load_to_postgres()