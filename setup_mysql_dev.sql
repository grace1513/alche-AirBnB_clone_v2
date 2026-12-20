-- Create the development database
CREATE DATABASE IF NOT EXISTS hbnb_dev_db;

-- Create the development user if it does not exist
CREATE USER IF NOT EXISTS 'hbnb_dev'@'localhost'
IDENTIFIED BY 'hbnb_dev_pwd';

-- Ensure the password is correct
ALTER USER 'hbnb_dev'@'localhost'
IDENTIFIED BY 'hbnb_dev_pwd';

-- Remove existing privileges to ensure the required permissions only
REVOKE ALL PRIVILEGES, GRANT OPTION
FROM 'hbnb_dev'@'localhost';

-- Grant all privileges on the development database
GRANT ALL PRIVILEGES ON hbnb_dev_db.*
TO 'hbnb_dev'@'localhost';

-- Grant SELECT privilege on performance_schema
GRANT SELECT ON performance_schema.*
TO 'hbnb_dev'@'localhost';
