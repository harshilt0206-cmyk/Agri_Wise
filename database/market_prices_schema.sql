CREATE DATABASE IF NOT EXISTS agriwise_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE agriwise_db;

CREATE TABLE IF NOT EXISTS market_prices (
  id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
  state VARCHAR(100) NOT NULL,
  district VARCHAR(120) NOT NULL,
  market VARCHAR(160) NOT NULL,
  commodity VARCHAR(160) NOT NULL,
  variety VARCHAR(160) NOT NULL DEFAULT '',
  grade VARCHAR(100) NOT NULL DEFAULT '',
  arrival_date DATE NOT NULL,
  min_price DECIMAL(12,2) NULL,
  max_price DECIMAL(12,2) NULL,
  modal_price DECIMAL(12,2) NULL,
  source VARCHAR(80) NOT NULL DEFAULT 'data.gov.in',
  record_hash CHAR(64) GENERATED ALWAYS AS (SHA2(CONCAT_WS('|',state,district,market,commodity,variety,grade,arrival_date),256)) STORED,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  UNIQUE KEY uq_market_observation_hash (record_hash),
  KEY idx_crop_date (commodity,arrival_date),
  KEY idx_district_date (district,arrival_date)
) ENGINE=InnoDB;
