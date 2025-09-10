from sqlalchemy import create_engine
from langchain_community.utilities import SQLDatabase
def database_connection():
    server = 'DESKTOP-J8HTREU'  

    database = 'alekhyadb'


    connection_string = (
        f"mssql+pyodbc://@{server}/{database}"
        "?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes"
    )


    engine = create_engine(connection_string)
 
    return engine