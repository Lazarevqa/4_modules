import pymysql
import os

class DBHelper:
    def __init__(self, db_type='mysql'):
        self.db_type = db_type
        self.connection = None
        self._connect()

    def _connect(self):
        if self.db_type == 'mysql':
            self.connection = pymysql.connect(
                host=os.getenv('DB_HOST', 'localhost'),
                user=os.getenv('DB_USER', 'app'),
                password=os.getenv('DB_PASS', 'pass'),
                database=os.getenv('DB_NAME', 'app'),
                port=int(os.getenv('DB_PORT', 3307)),
                cursorclass=pymysql.cursors.DictCursor
            )
        else:
            raise ValueError('Unsupported DB type')

    def execute_query(self, query, params=None):
        with self.connection.cursor() as cursor:
            cursor.execute(query, params)
            return cursor.fetchall()

    def get_last_payment_status(self, payment_type='payment'):
        # Исправлено: таблица для кредита — credit_request_entity
        table = 'payment_entity' if payment_type == 'payment' else 'credit_request_entity'
        query = f"SELECT status FROM {table} ORDER BY created DESC LIMIT 1"
        result = self.execute_query(query)
        return result[0]['status'] if result else None

    def close(self):
        if self.connection:
            self.connection.close()