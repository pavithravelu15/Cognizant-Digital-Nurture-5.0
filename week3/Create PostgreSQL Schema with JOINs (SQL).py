CREATE TABLE Department (
    dept_id SERIAL PRIMARY KEY,
    dept_name VARCHAR(50)
);

CREATE TABLE Employee (
    emp_id SERIAL PRIMARY KEY,
    emp_name VARCHAR(50),
    dept_id INT REFERENCES Department(dept_id)
);

INSERT INTO Department (dept_name)
VALUES ('IT'), ('HR');

INSERT INTO Employee (emp_name, dept_id)
VALUES ('Alice', 1), ('Bob', 2);

SELECT e.emp_name, d.dept_name
FROM Employee e
INNER JOIN Department d
ON e.dept_id = d.dept_id;