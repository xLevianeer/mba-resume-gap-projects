-- MySQL 8.0 InnoDB: Pessimistic Locking & Atomic Rollback Procedure
DELIMITER $$
CREATE PROCEDURE sp_transfer_funds(
  IN p_from_acct INT, IN p_to_acct INT, IN p_amount DECIMAL(12,2)
)
BEGIN
  DECLARE v_bal DECIMAL(12,2);
  DECLARE EXIT HANDLER FOR SQLEXCEPTION BEGIN ROLLBACK; RESIGNAL; END;
  IF p_amount <= 0 THEN SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Amount must be positive'; END IF;
  START TRANSACTION;
    SELECT balance INTO v_bal FROM accounts WHERE account_id = p_from_acct FOR UPDATE;
    IF v_bal < p_amount THEN SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Insufficient funds'; END IF;
    UPDATE accounts SET balance = balance - p_amount WHERE account_id = p_from_acct;
    UPDATE accounts SET balance = balance + p_amount WHERE account_id = p_to_acct;
    INSERT INTO ledger_tx(from_acct, to_acct, amount, tx_ts) VALUES (p_from_acct, p_to_acct, p_amount, NOW());
  COMMIT;
END$$
DELIMITER ;
