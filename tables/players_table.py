# Таблица игроков и особые действия с ними

from dbtable import *

class PlayersTable(DbTable):

    def table_name(self):
        return self.dbconn.prefix + "players"

    def columns(self):
        return {
            "country_id": [
                "INTEGER",
                "NOT NULL",
                "REFERENCES countries(country_id) ON DELETE CASCADE"
            ],
            "last_name": ["VARCHAR(50)", "NOT NULL"],
            "first_name": ["VARCHAR(50)", "NOT NULL"],
            "player_number": ["INTEGER", "NOT NULL"],
            "position": ["VARCHAR(30)", "NOT NULL"]
        }

    def primary_key(self):
        
        return ["country_id", "player_number"]

    def table_constraints(self):
        return ["PRIMARY KEY(country_id, player_number)"]

    def all_by_country_id(self, cid):
        sql = f"""
        SELECT last_name, first_name, player_number, position
        FROM {self.table_name()}
        WHERE country_id = %s
        ORDER BY player_number
        """
        cur = self.dbconn.conn.cursor()
        cur.execute(sql, (cid,))
        return cur.fetchall()

    def delete_player(self, cid, number):
        sql = f"""
        DELETE FROM {self.table_name()}
        WHERE country_id = %s AND player_number = %s
        """
        cur = self.dbconn.conn.cursor()
        cur.execute(sql, (cid, number))
        self.dbconn.conn.commit()
      
    
