import psycopg2
import logging
from config import Config

#to run: connect()

def connect():
    connection = psycopg2.connect(
                host = Config.PG_HOST,
                user = Config.PG_USER,
                password = Config.PG_PASSWORD,
                database = Config.PG_DB_NAME
            )
    if connection: 
        logging.info("[POSTGRES AUTH] Successful")
        return connection
    else:
        logging.error("[POSTGRES AUTH] Failed")
    
# if __name__ == '__main__':
#     asyncio.run(connect())