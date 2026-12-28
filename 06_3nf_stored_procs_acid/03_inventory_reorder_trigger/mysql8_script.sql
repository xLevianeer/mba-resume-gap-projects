-- MySQL 8.0: BEFORE/AFTER Triggers for Stockout Prevention & Audit Trail
CREATE TABLE stock_alerts (
  alert_id INT PRIMARY KEY AUTO_INCREMENT, sku VARCHAR(40), on_hand INT, alert_ts DATETIME DEFAULT NOW()
);
DELIMITER $$
CREATE TRIGGER trg_low_stock_alert AFTER UPDATE ON inventory
FOR EACH ROW
BEGIN
  IF NEW.qty_on_hand <= NEW.reorder_point AND OLD.qty_on_hand > OLD.reorder_point THEN
    INSERT INTO stock_alerts(sku, on_hand) VALUES (NEW.sku, NEW.qty_on_hand);
  END IF;
END$$
DELIMITER ;
