# Базовые действия с таблицами

from dbconnection import *

class DbTable:
    dbconn = None

    def __init__(self):
        return

    def table_name(self):
        return self.dbconn.prefix + "table"

    def columns(self):
        return {"test": ["integer", "PRIMARY KEY"]}

    def column_names(self):
        return sorted(self.columns().keys(), key = lambda x: x)

    def primary_key(self):
        return ['country_id']

    def column_names_without_id(self):
        res = sorted(self.columns().keys())
        for pk in self.primary_key():
            if pk in res:
                types = " ".join(self.columns()[pk]).lower()
                if "serial" in types:
                    res.remove(pk)
        return res


    def table_constraints(self):
        return []

    def create(self):
        sql = "CREATE TABLE " + self.table_name() + "("
        arr = [k + " " + " ".join(v) for k, v in sorted(self.columns().items(), key = lambda x: x[0])]
        sql += ", ".join(arr + self.table_constraints())
        sql += ")"
        cur = self.dbconn.conn.cursor()
        cur.execute(sql)
        self.dbconn.conn.commit()
        return

    def drop(self):
        sql = "DROP TABLE IF EXISTS " + self.table_name()
        cur = self.dbconn.conn.cursor()
        cur.execute(sql)
        self.dbconn.conn.commit()
        return
    def insert_one(self, vals):
        names = []

        for name, props in self.columns().items():
            if any("serial" in p.lower() for p in props):
                continue
            names.append(name)

        if len(names) != len(vals):
            raise ValueError(
                f"Несовпадение числа колонок ({len(names)}) "
                f"и значений ({len(vals)}) для таблицы {self.table_name()}"
            )

        placeholders = ", ".join(["%s"] * len(names))

        sql = f"""
            INSERT INTO {self.table_name()}
            ({', '.join(names)})
            VALUES ({placeholders})
        """

        cur = self.dbconn.conn.cursor()
        cur.execute(sql, vals)
        self.dbconn.conn.commit()

    
    
    def first(self):
        sql = f"SELECT * FROM {self.table_name()} ORDER BY {', '.join(self.primary_key())} LIMIT 1"
        cur = self.dbconn.conn.cursor()
        cur.execute(sql)
        return cur.fetchone()

    def last(self):
        sql = f"SELECT * FROM {self.table_name()} ORDER BY {', '.join([x + ' DESC' for x in self.primary_key()])} LIMIT 1"
        cur = self.dbconn.conn.cursor()
        cur.execute(sql)
        return cur.fetchone()

    def all(self):
        sql = f"SELECT * FROM {self.table_name()} ORDER BY {', '.join(self.primary_key())}"
        cur = self.dbconn.conn.cursor()
        cur.execute(sql)
        return cur.fetchall()

    def count(self):
        sql = f"SELECT COUNT(*) FROM {self.table_name()}"
        cur = self.dbconn.conn.cursor()
        cur.execute(sql)
        return cur.fetchone()[0]      
        
