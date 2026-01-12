# Дробков Богдан Иванович
# Вариант 25 
# Таблицы страны и футболисты без связей с другими таблицами.

import sys
sys.path.append('tables')

from project_config import *
from dbconnection import *
from tables.country_table import *
from tables.players_table import *

class Main:

    config = ProjectConfig()
    connection = DbConnection(config)

    def __init__(self):
        DbTable.dbconn = self.connection
        self.country_id = -1
        self.country_obj = None
        return
        
    def db_init(self):
        ct = CountriesTable()
        pt = PlayersTable()
        ct.create()
        pt.create()
        return

    def db_insert_somethings(self):
        ct = CountriesTable()
        pt = PlayersTable()

        # Страны
        ct.insert_one(["RUS", "Россия", "Европа"])
        ct.insert_one(["BRA", "Бразилия", "Южная и Латинская Америка"])
        ct.insert_one(["GER", "Германия", "Европа"])

        rus = ct.find_by_position(1)
        bra = ct.find_by_position(2)
        ger = ct.find_by_position(3)

        # Игроки России
        pt.insert_one([rus[0], "Акинфеев", "Игорь", 1, "Вратарь"])
        pt.insert_one([rus[0], "Дзюба", "Артем", 22, "Нападающий"])

        # Игроки Бразилии
        pt.insert_one([bra[0], "Silva", "Thiago", 3, "Защитник"])
        pt.insert_one([bra[0], "Neymar", "Jr", 10, "Нападающий"])

        # Игроки Германии
        pt.insert_one([ger[0], "Neuer", "Manuel", 1, "Вратарь"])
        pt.insert_one([ger[0], "Muller", "Thomas", 13, "Нападающий"])

    def db_drop(self):
        pt = PlayersTable()
        ct = CountriesTable()
        pt.drop()
        ct.drop()
        return

    def show_main_menu(self):
        menu = """Добро пожаловать!
Основное меню:
    1 - просмотр стран;
    2 - сброс и инициализация таблиц;
    9 - выход."""
        print(menu)
        return

    def read_next_step(self):
        return input("=> ").strip()

    def after_main_menu(self, next_step):
        if next_step == "2":
            self.db_drop()
            self.db_init()
            self.db_insert_somethings()
            print("Таблицы пересозданы!")
            return "0"
        elif next_step != "1" and next_step != "9":
            print("Выбрано неверное число!")
            return "0"
        else:
            return next_step

    
    def show_countries(self):
        self.country_id = -1
        menu = """Список стран:
№\tКод\tНазвание\t\tРегион"""
        print(menu)

        lst = CountriesTable().all()
        for i, c in enumerate(lst, start=1):
            print(f"{i}\t{c[1]}\t{c[2]:20}\t{c[3]}")

        menu = """Дальнейшие операции:
    0 - возврат в главное меню;
    3 - добавление страны;
    4 - удаление страны;
    5 - просмотр игроков;
    9 - выход."""
        print(menu)
        return

    def after_show_countries(self, next_step):
        while True:
            if next_step == "4":
                self.delete_country()
                return "1"
            elif next_step == "5":
                self.show_players_by_country()
                return "5"
            elif next_step != "0" and next_step != "9" and next_step != "3":
                print("Выбрано неверное число!")
                return "1"
            else:
                return next_step

    def show_add_country(self):
        data = []
    
        val = input("Код страны (max 10, 1 - отмена): ").strip()
        if val == "1":
            return
        while len(val) == 0 or len(val) > 10:
            val = input("Ошибка! Код должен быть от 1 до 10 символов (1 - отмена): ").strip()
            if val == "1":
                return
        data.append(val)
    
        val = input("Полное название (max 100): ").strip()
        while len(val) == 0 or len(val) > 100:
            val = input("Ошибка! Название должно быть от 1 до 100 символов: ").strip()
        data.append(val)
  
        allowed_regions = [
            "Азия",
            "Европа",
            "Африка",
            "Австралия и Океания",
            "Северная Америка",
            "Южная и Латинская Америка"
        ]

        print("Доступные регионы:")
        for r in allowed_regions:
            print(" -", r)

        val = input("Регион: ").strip()
        while val not in allowed_regions:
            val = input("Ошибка! Выберите регион из списка выше: ").strip()
        data.append(val)

        CountriesTable().insert_one(data)
        print("Страна добавлена")
        return

    def delete_country(self):
        num = input("Номер строки страны (0 - отмена): ").strip()
        if not num.isdigit() or num == "0":
            return

        country = CountriesTable().find_by_position(int(num))
        if not country:
            print("Некорректный номер")
            return

        cur = self.connection.conn.cursor()
        cur.execute(
            f"DELETE FROM {CountriesTable().table_name()} WHERE country_id = %s",
            (country[0],)
        )
        self.connection.conn.commit()
        print("Страна удалена")
        return

    
    def show_players_by_country(self):
        if self.country_id == -1:
            num = input("Номер строки страны (0 - отмена): ").strip()
            if not num.isdigit() or num == "0":
                return "1"

            country = CountriesTable().find_by_position(int(num))
            if not country:
                print("Некорректный номер")
                return "1"

            self.country_id = country[0]
            self.country_obj = country

        print("Игроки сборной:", self.country_obj[1])
        lst = PlayersTable().all_by_country_id(self.country_id)

        print(f"{'№':<4}{'Номер':<8}{'Фамилия':<15}{'Имя':<12}{'Позиция':<15}")
        for i, p in enumerate(lst, start=1):
            print(f"{i:<4}{p[2]:<8}{p[0]:<15}{p[1]:<12}{p[3]:<15}")


        menu = """Дальнейшие операции:
    0 - возврат в главное меню;
    1 - возврат к списку стран;
    6 - добавление игрока;
    7 - удаление игрока;
    9 - выход."""
        print(menu)
        return

    def show_add_player(self):
        data = [self.country_id]
    
        val = input("Фамилия (max 50, 1 - отмена): ").strip()
        if val == "1":
            return
        while len(val) == 0 or len(val) > 50:
            val = input("Ошибка! Фамилия должна быть от 1 до 50 символов: ").strip()
        data.append(val)
    
        val = input("Имя (max 50): ").strip()
        while len(val) == 0 or len(val) > 50:
            val = input("Ошибка! Имя должно быть от 1 до 50 символов: ").strip()
        data.append(val)
    
        existing_numbers = [
            p[2] for p in PlayersTable().all_by_country_id(self.country_id)
        ]

        val = input("Номер игрока: ").strip()
        while not val.isdigit() or int(val) in existing_numbers:
            if not val.isdigit():
                val = input("Ошибка! Введите целое число: ").strip()
            else:
                val = input("Ошибка! Такой номер уже занят. Введите другой: ").strip()
        data.append(int(val))

    
        val = input("Позиция (max 30): ").strip()
        while len(val) == 0 or len(val) > 30:
            val = input("Ошибка! Позиция должна быть от 1 до 30 символов: ").strip()
        data.append(val)

        PlayersTable().insert_one(data)
        print("Игрок добавлен")
        return


    def delete_player(self):
        num = input("Номер строки игрока (0 - отмена): ").strip()
        if not num.isdigit() or num == "0":
            return

        lst = PlayersTable().all_by_country_id(self.country_id)
        if int(num) > len(lst):
            print("Некорректный номер")
            return

        p = lst[int(num) - 1]

        cur = self.connection.conn.cursor()
        cur.execute(
            f"""
            DELETE FROM {PlayersTable().table_name()}
            WHERE country_id = %s AND player_number = %s
            """,
            (self.country_id, p[2])
        )
        self.connection.conn.commit()
        print("Игрок удалён")


    

    def main_cycle(self):
        current_menu = "0"
        next_step = None

        while current_menu != "9":

        
            if current_menu == "0":
                self.show_main_menu()
                next_step = self.read_next_step()
                current_menu = self.after_main_menu(next_step)

        
            elif current_menu == "1":
                self.show_countries()
                next_step = self.read_next_step()

                if next_step == "3":
                    self.show_add_country()
                    current_menu = "1"

                else:
                    current_menu = self.after_show_countries(next_step)

            elif current_menu == "5":
                self.show_players_by_country()
                next_step = self.read_next_step()

                if next_step == "6":
                    self.show_add_player()
                    current_menu = "5"

                elif next_step == "7":
                    self.delete_player()
                    current_menu = "5"

                elif next_step == "1":
                    self.country_id = -1
                    self.country_obj = None
                    current_menu = "1"

                elif next_step == "0":
                    current_menu = "0"

                elif next_step == "9":
                    current_menu = "9"

                else:
                    print("Выбрано неверное число!")
                    current_menu = "5"

        print("До свидания!")
        return



m = Main()
m.main_cycle()
# m.test()

    
