class Company:
    def __init__(self, company_id, company_name , address, phone):
        self.company_id = company_id
        self.company_name = company_name
        self.address = address
        self.phone = phone
    
    def add_company(self, db):
        query = "insert into Company (company_id, company_name , address, phone) values(%s, %s, %s, %s)"
        pramas = (self.company_id, self.company_name, self.address, self.phone)
        db.execute_query(query, pramas)

    def update_company(self, db):
        query = "update Company set company_name = %s, address = %s, phone = %s where company_id = %s"
        pramas = (self.company_name, self.address, self.phone, self.company_id)
        db.execute_query(query, pramas)

    @staticmethod
    def delete_company(db, company_id):
        query = "delete from Company where company_id = %s"
        db.execute_query(query, (company_id,))
        return db.cursor.rowcount > 0

    @staticmethod
    def search_company(db, company_id):
        query = "Select * from Company where company_id = %s"
        return db.fetch_one(query, (company_id,))