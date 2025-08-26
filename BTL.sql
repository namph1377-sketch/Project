-- Tạo cơ sở dữ liệu
CREATE DATABASE BTL;

-- Sử dụng cơ sở dữ liệu BTL
USE BTL;
CREATE TABLE company (
    company_id INT AUTO_INCREMENT PRIMARY KEY,
    company_name VARCHAR(255),
    address TEXT,
    phone VARCHAR(50)
);
CREATE TABLE product (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    image_name VARCHAR(255),
    image_path TEXT,
    image_base64 LONGTEXT,
    product_name VARCHAR(255) DEFAULT NULL,
    manufacturer_id INT,
    importer_id INT,
    manufacturing_date DATE DEFAULT NULL,
    expiry_date DATE DEFAULT NULL,
    product_type VARCHAR(100)
    );
CREATE TABLE Company_importer (
    Company_importer_id INT AUTO_INCREMENT PRIMARY KEY,
    Company_importer_name VARCHAR(255) DEFAULT NULL,
    Address_importer TEXT DEFAULT NULL,
    Phone_importer VARCHAR(50) DEFAULT NULL
);
