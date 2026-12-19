USE ShopLab;
GO

-- V5 duzeltmesi: app_login artik db_owner degil
ALTER ROLE db_owner DROP MEMBER app_login;
GO

IF DATABASE_PRINCIPAL_ID('app_role') IS NULL
    CREATE ROLE app_role;
GO

GRANT SELECT ON dbo.products TO app_role;
GRANT SELECT, INSERT ON dbo.orders TO app_role;
GRANT SELECT ON dbo.support_tickets TO app_role;
GRANT SELECT ON dbo.users TO app_role;

-- Hassas kolonlara erisimi engelle
DENY SELECT ON dbo.users(password_hash, salary, card_last4) TO app_role;

IF IS_ROLEMEMBER('app_role', 'app_login') = 0
    ALTER ROLE app_role ADD MEMBER app_login;
GO

-- V4 duzeltmesi: Row-Level Security ile siparis sahipligi
CREATE SCHEMA Security;
GO
CREATE FUNCTION Security.fn_orders_filter(@user_id INT)
RETURNS TABLE WITH SCHEMABINDING
AS
RETURN SELECT 1 AS ok
WHERE @user_id = CAST(SESSION_CONTEXT(N'user_id') AS INT);
GO
CREATE SECURITY POLICY Security.OrdersPolicy
ADD FILTER PREDICATE Security.fn_orders_filter(user_id) ON dbo.orders
WITH (STATE = ON);
GO
