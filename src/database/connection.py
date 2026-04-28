import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

def get_engine():
    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")
    host = os.getenv("DB_HOST")
    port = os.getenv("DB_PORT")
    db = os.getenv("DB_NAME")

    connection_string = f'postgresql://{user}:{password}@{host}:{port}/{db}'

    return create_engine(connection_string)


if __name__ == "__main__":
    engine = get_engine()
    print("Conexão OK!")