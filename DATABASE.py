import mysql.connector
import json
from tkinter import messagebox

class Database:
    def __init__(self):    
        with open("Team.json", "r", encoding="utf-8") as file:
            config = json.load(file)
        self.conn = mysql.connector.connect(**config)
        self.cursor = self.conn.cursor()
    
    def execute_query(self, query, params=None):
            try:
                if params:
                    self.cursor.execute(query, params)
                else:
                    self.cursor.execute(query)
                self.conn.commit()
                return True  # Thành công
            except mysql.connector.Error as err:
                messagebox.showerror("Lỗi cơ sở dữ liệu", f"Lỗi MySQL: {err}")
                return False
            except Exception as e:
                messagebox.showerror("Lỗi không xác định", f"Không thể thực thi truy vấn: {str(e)}")
                return False
    
    def fetch_one(self, query, params=None):
        if params:
            self.cursor.execute(query, params)
        else:
            self.cursor.execute(query)
        return self.cursor.fetchone()
    
    def fetch_all(self, query, params=None):
        if params:
            self.cursor.execute(query, params)
        else:
            self.cursor.execute(query)
        return self.cursor.fetchall()
