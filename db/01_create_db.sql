IF DB_ID('ShopLab') IS NULL CREATE DATABASE ShopLab;
GO
IF SUSER_ID('app_login') IS NULL CREATE LOGIN app_login WITH PASSWORD = 'LabOnly_Pass1!', CHECK_POLICY = OFF;
GO
USE ShopLab;
GO
-- Bilerek zayif: uygulama db_owner yetkisiyle baglaniyor (V5). Sertlestirmede degisecek.
IF USER_ID('app_login') IS NULL CREATE USER app_login FOR LOGIN app_login;
ALTER ROLE db_owner ADD MEMBER app_login;
GO
