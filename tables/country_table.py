# Таблица стран и особые действия с ней

from dbtable import *

class CountriesTable(DbTable):

    def table_name(self):
        return self.dbconn.prefix + "countries"

    def columns(self):
        return {
            "country_id": ["SERIAL", "PRIMARY KEY"],
            "short_name": ["VARCHAR(10)", "NOT NULL", "UNIQUE"],
            "full_name": ["VARCHAR(100)", "NOT NULL"],
            "region": [
                "VARCHAR(50)",
                "NOT NULL",
                "CHECK (region IN ("
                "'Азия','Европа','Африка',"
                "'Австралия и Океания',"
                "'Северная Америка',"
                "'Южная и Латинская Америка'))"
            ]
        }

    def find_by_position(self, num):
        sql = f"""
        SELECT * FROM {self.table_name()}
        ORDER BY country_id
        LIMIT 1 OFFSET %s
        """
        cur = self.dbconn.conn.cursor()
        cur.execute(sql, (num - 1,))
        return cur.fetchone()

    def delete(self, cid):
        sql = f"DELETE FROM {self.table_name()} WHERE country_id = %s"
        cur = self.dbconn.conn.cursor()
        cur.execute(sql, (cid,))
        self.dbconn.conn.commit()

    def update(self, cid, short, full, region):
        sql = f"""
        UPDATE {self.table_name()}
        SET short_name = %s,
            full_name = %s,
            region = %s
        WHERE country_id = %s
        """
        cur = self.dbconn.conn.cursor()
        cur.execute(sql, (short, full, region, cid))
        self.dbconn.conn.commit()

    def all(self):
        sql = f"""
            SELECT country_id, short_name, full_name, region
            FROM {self.table_name()}
            ORDER BY country_id
        """
        cur = self.dbconn.conn.cursor()
        cur.execute(sql)
        return cur.fetchall()
   
