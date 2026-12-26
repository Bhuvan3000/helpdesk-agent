CREATE TABLE employees (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  department TEXT NOT NULL,
  manager TEXT NOT NULL
);
CREATE TABLE leave_balances (
  employee_id TEXT REFERENCES employees(id),
  leave_type TEXT,
  total INT NOT NULL,
  used INT NOT NULL,
  PRIMARY KEY (employee_id, leave_type)
);
INSERT INTO employees VALUES
 ('E101','Asha Rao','Engineering','Vikram Shah'),
 ('E102','Rahul Verma','Finance','Neha Iyer'),
 ('E103','Sara Khan','HR','Neha Iyer');
INSERT INTO leave_balances VALUES
 ('E101','casual',12,3),('E101','sick',10,1),('E101','earned',18,6),
 ('E102','casual',12,7),('E102','sick',10,2),('E102','earned',18,4),
 ('E103','casual',12,0),('E103','sick',10,5),('E103','earned',18,10);
CREATE ROLE reader LOGIN PASSWORD 'reader';
GRANT SELECT ON employees, leave_balances TO reader;
