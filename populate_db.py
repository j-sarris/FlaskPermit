import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Database connection details from .env
DB_CONFIG = {
    'host': os.getenv('MYSQL_HOST'),
    'user': os.getenv('MYSQL_USER'),
    'password': os.getenv('MYSQL_PASSWORD'),
    'database': os.getenv('MYSQL_DB')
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
    

def create_tables(connection):
    """Create tables based on SQL schema (if not already created)."""
    
    # Create adeies table 
    create_adeies_table = """
    CREATE TABLE IF NOT EXISTS `adeies` (
        `id` INT(11) NOT NULL AUTO_INCREMENT PRIMARY KEY,
        `name_a` VARCHAR(30) NOT NULL,
        `transferable` TINYINT(1) NOT NULL
    );
    """
    
    # Create employ table 
    create_employ_table = """
    CREATE TABLE IF NOT EXISTS `employ` (
        `id` INT(11) NOT NULL AUTO_INCREMENT PRIMARY KEY,
        `name` VARCHAR(30) NOT NULL,
        `surname` VARCHAR(30) NOT NULL,
        `email` VARCHAR(30) NOT NULL,
        `category` VARCHAR(20) NOT NULL,
        `klados` VARCHAR(40) NOT NULL,
        `telephone` INT(11) NOT NULL,
        `repo` TINYINT(1) DEFAULT 0,
        `isDeleted` TINYINT(4) NOT NULL DEFAULT 0
    );
    """
    
    # Create usedadeia table 
    create_usedadeia_table = """
    CREATE TABLE IF NOT EXISTS `usedadeia` (
        `id` INT(11) NOT NULL AUTO_INCREMENT PRIMARY KEY,
        `employid` INT(11) NOT NULL,
        `adeiaid` INT(11) NOT NULL,
        `from` DATE NOT NULL,
        `until` DATE NOT NULL,
        `numberdays` INT(11) NOT NULL,
        `year` YEAR(4) NOT NULL,
        FOREIGN KEY (`employid`) REFERENCES `employ`(`id`) ON DELETE CASCADE ON UPDATE CASCADE,
        FOREIGN KEY (`adeiaid`) REFERENCES `adeies`(`id`) ON DELETE CASCADE ON UPDATE CASCADE
    );
    """
    
    # Create users table 
    create_users_table = """
    CREATE TABLE IF NOT EXISTS `users` (
        `id` INT(3) NOT NULL AUTO_INCREMENT PRIMARY KEY,
        `login` VARCHAR(8) DEFAULT NULL,
        `password` VARCHAR(60) DEFAULT NULL
    );
    """
    
    # Create dikaioutai table 
    create_dikaioutai_table = """
    CREATE TABLE IF NOT EXISTS `dikaioutai` (
        `id` INT(11) NOT NULL AUTO_INCREMENT PRIMARY KEY,
        `idemploy` INT(11) NOT NULL,
        `idadeia` INT(11) NOT NULL,
        `year` YEAR(4) NOT NULL,
        `numdate` INT(11) NOT NULL,
        FOREIGN KEY (`idemploy`) REFERENCES `employ`(`id`) ON DELETE CASCADE ON UPDATE CASCADE,
        FOREIGN KEY (`idadeia`) REFERENCES `adeies`(`id`) ON DELETE CASCADE ON UPDATE CASCADE
    );
    """
    
    # Create cursor and execute queries 
    cursor = connection.cursor()
    print("Creating tables...")
    
    try:
        cursor.execute(create_adeies_table)
        cursor.execute(create_employ_table)
        cursor.execute(create_usedadeia_table)
        cursor.execute(create_users_table)
        cursor.execute(create_dikaioutai_table)
        connection.commit()
        print("Tables created successfully.")
    except Error as e:
        print(f"Error while creating tables: {e}")
        connection.rollback()


def populate_adeies(connection):
    """Populate the `adeies` table with sample data."""
    cursor = connection.cursor()

    adeies_data = [
        ('Αναρρωτική', 0),
        ('Υπεύθυνη δήλωση', 0),
        ('Γονικής ανατροφής', 0),
        ('Άνευ αποδοχών', 0),
        ('Εκπαιδευτική', 0),
        ('Αιμοδοσίας', 1),
        ('Πένθους', 0),
        ('Γάμου', 0),
        ('Γονική', 0),
        ('Αναρρωτική τέκνου', 0),
        ('Κανονική', 1),
        ('Γυναικολογικού Ελέγχου', 0),
    ]

    insert_query = "INSERT INTO `adeies` (`name_a`, `transferable`) VALUES (%s, %s)"
    try:
        cursor.executemany(insert_query, adeies_data)
        connection.commit()
        print("Adeies table populated successfully.")
    except Error as e:
        print(f"Error populating `adeies` table: {e}")
        connection.rollback()

def populate_employ(connection):
    """Populate the `employ` table with sample data."""
    cursor = connection.cursor()

    employ_data = [
        ('Ελένη', 'Δημητρίου', 'eleni.dimitriou@email.com', 'Διοικητικός', 'ΠΕ Διοικητικού-Λογιστικού', 2233),
        ('Ευγενία', 'Χρονοπούλου', 'nina@gmail.com', 'Διοικητικός', 'ΠΕ Χημικός', 4012),
        ('Ιωάννης', 'Γιατρόπουλος', 'iatropoulos@ath.email.gr', 'Διοικητικός', 'ΠΕ Πληροφορικής', 7575),
    ]
    insert_query = "INSERT INTO `employ` (`name`, `surname`, `email`, `category`, `klados`, `telephone`) VALUES (%s, %s, %s, %s, %s, %s)"
    try:
        cursor.executemany(insert_query, employ_data)
        connection.commit()
        print("Employ table populated successfully.")
    except Error as e:
        print(f"Error populating `employ` table: {e}")
        connection.rollback()

def populate_usedadeia(connection):
    """Populate the `usedadeia` table with sample data."""
    cursor = connection.cursor()

    usedadeia_data = [
        (1, 1, '2025-09-10', '2025-09-12', 2, '2025'),
        (2, 5, '2025-09-01', '2025-09-05', 4, '2025'),
        (3, 8, '2025-09-06', '2025-09-10', 4, '2025'),
    ]
    insert_query = "INSERT INTO `usedadeia` (`employid`, `adeiaid`, `from`, `until`, `numberdays`, `year`) VALUES (%s, %s, %s, %s, %s, %s)"
    try:
        cursor.executemany(insert_query, usedadeia_data)
        connection.commit()
        print("Usedadeia table populated successfully.")
    except Error as e:
        print(f"Error populating `usedadeia` table: {e}")
        connection.rollback()

def populate_users(connection):
    """Populate the `users` table with sample data."""
    cursor = connection.cursor()

    users_data = [
        ('yannis', '$2b$12$XuLtnw4xl3wWVN11bOyvze2gs3EAI2d5NtsK..5EJK46iTNqpyeo.'),  # Example of a hashed password
    ]
    insert_query = "INSERT INTO `users` (`login`, `password`) VALUES (%s, %s)"
    try:
        cursor.executemany(insert_query, users_data)
        connection.commit()
        print("Users table populated successfully.")
    except Error as e:
        print(f"Error populating `users` table: {e}")
        connection.rollback()

def main():
    """Main function to populate the database."""
    print("Starting script...")

    connection = connect_to_db()
    if connection:
        print("Creating tables...")
        create_tables(connection)
        
        # Populating data
        print("Populating tables...")
        populate_adeies(connection)
        populate_employ(connection)
        populate_usedadeia(connection)
        populate_users(connection)
        
        print("Database populated successfully.")
        connection.close()
    else:
        print("Failed to connect to the database.")

if __name__ == "__main__":
    main()