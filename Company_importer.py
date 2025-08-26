class Company_importer:
    def __init__(self, company_importer_id, company_importer_name, address_importer, phone_importer):
        self.company_importer_id = company_importer_id
        self.company_importer_name = company_importer_name
        self.address_importer = address_importer
        self.phone_importer = phone_importer
    
    def add_company_importer(self, db):
        query = "insert into Company_importer (company_importer_id, company_importer_name, address_importer, phone_importer) values(%s, %s, %s, %s)"
        pramas = (self.company_importer_id, self.company_importer_name, self.address_importer, self.phone_importer)
        db.execute_query(query, pramas)

    def update_company_importer(self, db):
        query = "update Company_importer set company_importer_name = %s, address_importer = %s, phone_importer = %s where company_importer_id = %s"
        pramas = (self.company_importer_name, self.address_importer, self.phone_importer, self.company_importer_id)
        db.execute_query(query, pramas)

    @staticmethod
    def delete_company_importer(db, company_importer_id):
        query = "delete from Company_importer where company_importer_id = %s"
        db.execute_query(query, (company_importer_id,))
        return db.cursor.rowcount > 0

    @staticmethod
    def search_company_importer(db, company_importer_id):
        query = "Select * from Company_importer where company_importer_id = %s"
        return db.fetch_one(query, (company_importer_id,))