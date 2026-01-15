import pymysql

def get_db_connection():
    try:
        connection = pymysql.connect(
            host="localhost",
            user="root",
            password="admin123",      # password
            db="task_manager",        # database name
            cursorclass=pymysql.cursors.DictCursor
        )
        return connection
    
    except pymysql.MySQLError as e:
        print(f"[Error] Could not connect to MySQL: {e}")
        return None
