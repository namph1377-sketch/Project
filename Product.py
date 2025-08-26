class Product:
    def __init__(self, product_id, image_name, image_path, image_base64, product_name, manufacturer_id, importer_id, manufacturing_date, expiry_date, product_type):
        self.product_id = product_id
        self.image_name = image_name
        self.image_path = image_path
        self.image_base64 = image_base64
        self.product_name = product_name
        self.manufacturer_id = manufacturer_id
        self.importer_id = importer_id
        self.manufacturing_date = manufacturing_date
        self.expiry_date = expiry_date
        self.product_type = product_type
    
    def add_product(self, db):
        query = "insert into Product (product_id, image_name, image_path, image_base64, product_name, manufacturer_id, importer_id, manufacturing_date, expiry_date, product_type) values(%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
        pramas = (self.product_id, self.image_name, self.image_path, self.image_base64, self.product_name, self.manufacturer_id, self.importer_id , self.manufacturing_date, self.expiry_date, self.product_type)
        db.execute_query(query, pramas)

    def update_product(self, db):
        query = "update Product set image_name = %s, image_path = %s, image_base64 = %s, product_name = %s, manufacturer_id = %s, importer_id = %s, manufacturing_date = %s, expiry_date = %s, product_type = %s where product_id = %s"
        pramas = (self.image_name, self.image_path, self.image_base64, self.product_name, self.manufacturer_id, self.importer_id , self.manufacturing_date, self.expiry_date, self.product_type, self.product_id)
        db.execute_query(query, pramas)

    @staticmethod
    def delete_product(db, product_id):
        query = "delete from Product where product_id = %s"
        db.execute_query(query, (product_id,))
        return db.cursor.rowcount > 0

    @staticmethod
    def search_product(db, product_id):
        query = "Select * from Product where product_id = %s"
        return db.fetch_one(query, (product_id,))
    
    @staticmethod
    def get_all_product_with_company_info(db):
        query = """
        SELECT
            P.image_path, 
            P.product_name,
            P.manufacturing_date, 
            P.expiry_date, 
            P.product_type,

            C.company_name, 
            C.address, 
            C.phone,

            I.company_importer_name, 
            I.address_importer, 
            I.phone_importer

        FROM Product P
        LEFT JOIN Company C ON P.manufacturer_id = C.company_id
        LEFT JOIN Company_importer I ON P.importer_id = I.company_importer_id;
        """
        return db.fetch_all(query)