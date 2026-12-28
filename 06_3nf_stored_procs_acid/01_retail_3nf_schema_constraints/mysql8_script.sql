-- MySQL 8.0: Strict 3NF Schema with PK, FK, UNIQUE, NOT NULL & CHECK Constraints
CREATE TABLE customers (
  customer_id INT PRIMARY KEY AUTO_INCREMENT,
  email VARCHAR(150) NOT NULL UNIQUE,
  segment ENUM('Consumer','Corporate','Home Office') NOT NULL
);
CREATE TABLE products (
  sku VARCHAR(40) PRIMARY KEY,
  category VARCHAR(60) NOT NULL,
  unit_cost DECIMAL(10,2) NOT NULL CHECK (unit_cost >= 0),
  list_price DECIMAL(10,2) NOT NULL,
  CONSTRAINT chk_price_gte_cost CHECK (list_price >= unit_cost)
);
CREATE TABLE orders (
  order_id INT PRIMARY KEY AUTO_INCREMENT,
  customer_id INT NOT NULL,
  order_date DATE NOT NULL,
  FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);
CREATE TABLE order_items (
  order_id INT NOT NULL,
  sku VARCHAR(40) NOT NULL,
  qty INT NOT NULL CHECK (qty > 0),
  discount_pct DECIMAL(5,4) NOT NULL DEFAULT 0 CHECK (discount_pct BETWEEN 0 AND 0.20),
  PRIMARY KEY (order_id, sku),
  FOREIGN KEY (order_id) REFERENCES orders(order_id),
  FOREIGN KEY (sku) REFERENCES products(sku)
);
