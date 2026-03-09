from services.db_service import DBService


class TrendCleanup:

    def remove_irrelevant(self):

        conn = DBService().get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            DELETE FROM trends
            WHERE filtered = FALSE
        """)

        conn.commit()

        print("Irrelevant trends removed")