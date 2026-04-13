CREATE DATABASE it_incident_db;

USE it_incident_db;

CREATE TABLE incidents (
    incident_id INT PRIMARY KEY,
    category VARCHAR(50),
    severity VARCHAR(20),
    technician VARCHAR(50),
    incident_date DATETIME,
    resolved_date DATETIME,
    resolution_time_hours INT,
    sla_hours INT,
    sla_breached INT,
    status VARCHAR(30),
    location VARCHAR(100)
);

select * from incidents;
delete from incidents;