CREATE TABLE IF NOT EXISTS employees (
    employee_id VARCHAR(20) PRIMARY KEY,
    annual_leave_balance NUMERIC(4,1) NOT NULL CHECK (annual_leave_balance >= 0)
);
INSERT INTO employees (employee_id, annual_leave_balance) VALUES
    ('E102', 12.5), ('E103', 8.0), ('E104', 15.0)
ON CONFLICT (employee_id) DO NOTHING;
