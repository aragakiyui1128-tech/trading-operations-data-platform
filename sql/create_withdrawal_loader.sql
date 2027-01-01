-- Purpose:
-- Create a dedicated PostgreSQL role for withdrawal loading.
--
-- Prerequisites:
-- 1. Connect to the 'trading_ops_dev' database.
-- 2. The staging schema and staging.withdrawals table must exist.
-- 3. Run this script with sufficient privileges to create roles
--    and grant the required permissions.
--
-- Granted privileges:
-- 1. CONNECT on database 'trading_ops_dev'.
-- 2. USAGE on schema 'staging'.
-- 3. 'SELECT', 'TRUNCATE', and 'INSERT' on 'staging.withdrawals'
--
-- Notes:
-- Set the role password separately.
-- CREATE ROLE fails if 'withdrawal_loader' already exists.

CREATE ROLE withdrawal_loader
    WITH
        LOGIN
        NOSUPERUSER
        NOCREATEDB
        NOCREATEROLE;

GRANT CONNECT
ON DATABASE trading_ops_dev
TO withdrawal_loader;

GRANT USAGE
ON SCHEMA staging
TO withdrawal_loader;

GRANT
    SELECT,
    TRUNCATE,
    INSERT
ON staging.withdrawals
TO withdrawal_loader;
