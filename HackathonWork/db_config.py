import oracledb  # modern replacement for cx_Oracle

def get_connection():
    connection = oracledb.connect(
        user="system",
        password="Oracle1234*",
        dsn="localhost:1521/1ef1fc99a3c34851aa4cbad30f95cb85"  # Update to your correct service name
    )
    return connection
