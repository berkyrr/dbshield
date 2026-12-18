USE ShopLab;
GO
CREATE TABLE dbo.users (
  id INT IDENTITY PRIMARY KEY,
  username NVARCHAR(50) UNIQUE NOT NULL,
  password_hash NVARCHAR(200) NOT NULL,
  full_name NVARCHAR(100),
  email NVARCHAR(150),
  phone NVARCHAR(40),
  card_last4 CHAR(4),
  salary DECIMAL(10,2),
  role NVARCHAR(20) DEFAULT 'user'
);
CREATE TABLE dbo.products (id INT IDENTITY PRIMARY KEY, name NVARCHAR(100), price DECIMAL(10,2), stock INT);
CREATE TABLE dbo.orders (
  id INT IDENTITY PRIMARY KEY,
  user_id INT REFERENCES dbo.users(id),
  product_id INT REFERENCES dbo.products(id),
  quantity INT,
  created_at DATETIME2 DEFAULT SYSDATETIME()
);
CREATE TABLE dbo.support_tickets (id INT IDENTITY PRIMARY KEY, user_id INT, subject NVARCHAR(200), body NVARCHAR(MAX));
GO
