from math import ceil
from config.db_config import get_connection;

class NotesModel:

    def create(self, data):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        query = "INSERT INTO smart_notes(title,description,category,priority) VALUES(%s, %s, %s, %s)"

        cursor.execute(query, (
            data["title"],
            data["description"],
            data["category"],
            data["priority"]
        ))

        conn.commit()
        result = cursor.lastrowid
        conn.close()

        return self.fetch_by_id(result)

    def update(self,data):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        query = "UPDATE smart_notes SET title=%s, description=%s, category=%s, priority=%s, updated_on=CURRENT_TIMESTAMP WHERE id=%s"

        cursor.execute(query,(
            data["title"],
            data["description"],
            data["category"],
            data["priority"],
            data["id"]
        ))
        
        rowcount = cursor.rowcount
        conn.commit()
        conn.close()
        
        return {
            "rowcount":rowcount,
            "updatedRow":self.fetch_by_id(data["id"])
        }

    @staticmethod
    def delete(id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        query = "DELETE FROM smart_notes WHERE id=%s"

        cursor.execute(query,(id,))

        result = cursor.rowcount

        conn.commit()
        conn.close()

        return result

    def fetch(self,limit,offset):
        limit = 10
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        
        query = "SELECT * FROM smart_notes ORDER BY updated_on DESC LIMIT %s offset %s"

        cursor.execute(query,(limit,offset,))
        result = cursor.fetchall()

        cursor.execute("SELECT COUNT(*) as total FROM smart_notes")
        count = cursor.fetchone()

        for row in result:
            self.makeIsoformat(row)
          
        conn.close()

        return {
            "data":result,
            "pagination":{
                "limit":limit,
                "offset":offset,
                "total":count["total"],
                "totalPages":ceil(count["total"] / limit)
            }
        }
    
    def fetch_by_id(self,id):
        conn = get_connection() 
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM smart_notes where id=%s"

        cursor.execute(query,(id,))
        result = cursor.fetchone()
        self.makeIsoformat(result)
        conn.close()

        return result
        
    @staticmethod
    def makeIsoformat(row):
        row['created_on'] = row["updated_on"].isoformat()
        row['updated_on'] = row["updated_on"].isoformat()
