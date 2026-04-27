-- ─────────────────────────────────────────────────────────────────
-- Eco Cycle Tech - Database Setup
-- Run this file in MySQL Workbench or via: mysql -u root -p < schema.sql
-- ─────────────────────────────────────────────────────────────────

-- 1. Create the database (skip if it already exists)
CREATE DATABASE IF NOT EXISTS eco_cycle_tech
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE eco_cycle_tech;

-- ─────────────────────────────────────────────────────────────────
-- 2. Create the pickup_requests table
--    (Includes description + image_path for the new features)
-- ─────────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS pickup_requests (
    id          INT           AUTO_INCREMENT PRIMARY KEY,
    name        VARCHAR(100)  NOT NULL,
    email       VARCHAR(150)  NOT NULL,
    phone       VARCHAR(20)   NOT NULL,
    address     TEXT          NOT NULL,
    waste_type  VARCHAR(100)  NOT NULL,
    description TEXT,                        -- ← NEW: waste description
    image_path  VARCHAR(255),                -- ← NEW: path to uploaded image
    status      ENUM('Pending', 'Collected', 'Recycled') DEFAULT 'Pending',
    created_at  TIMESTAMP     DEFAULT CURRENT_TIMESTAMP
);

-- ─────────────────────────────────────────────────────────────────
-- 3. If the table already exists, add the new columns like this:
--    (Comment out CREATE TABLE above and run only these lines)
-- ─────────────────────────────────────────────────────────────────
-- ALTER TABLE pickup_requests ADD COLUMN description TEXT;
-- ALTER TABLE pickup_requests ADD COLUMN image_path VARCHAR(255);

-- ─────────────────────────────────────────────────────────────────
-- 4. Optional: insert a sample row to verify everything works
-- ─────────────────────────────────────────────────────────────────
-- INSERT INTO pickup_requests (name, email, phone, address, waste_type, description, image_path)
-- VALUES ('Test User', 'test@email.com', '9876543210', '123 Main St', 'Laptop',
--         'Old Dell laptop, non-functional', NULL);
