from config.db_config import get_connection


class AuthModel:

    @staticmethod
    def get_user_by_email(email: str):
        try:
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)

            query = """
                SELECT id, name, email, password_hash, role, is_active
                FROM users
                WHERE email = %s
                LIMIT 1
            """

            cursor.execute(query, (email,))
            user = cursor.fetchone()

            cursor.close()
            conn.close()

            return user

        except Exception as e:
            print("Database error:", e)
            return None