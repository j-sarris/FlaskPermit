DB_CONFIG = {
    'host': 'localhost',           # MySQL host (usually localhost for local MySQL)
    'user': 'hr',                  # MySQL username
    'password': 'prosopiko_ntua',  # MySQL password
    'database': 'prosopiko_db',    # The database you want to connect to
}

def connect_to_db():
    """Test connection to the database."""
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        print("Connection successful!")
        return connection
    except mysql.connector.Error as e:
        print(f"Error while connecting to MySQL: {e}")
        return None
    except Exception as ex:
        print(f"Unexpected error: {ex}")
        return None