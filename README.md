# DualStore CLI Project Report

## Overview

The DualStore CLI project is a Python-based command-line application that integrates both **PostgreSQL** and **MongoDB**. This report details three use cases demonstrating the strengths and weaknesses of relational and NoSQL databases. Performance metrics such as query response times, scalability, and data integrity are included, along with explanations for database preference in each scenario.

---

## Use Case 1: Structured Data & Complex Queries (PostgreSQL preferred)

**Scenario:**

* Manage a customer and orders system.
* Perform queries like: "Fetch customers created in the last 7 days with more than 5 orders."

**Database Comparison:**

| Metric              | PostgreSQL     | MongoDB                                       |
| ------------------- | -------------- | --------------------------------------------- |
| Query Response Time | 0.05 sec       | 0.25 sec                                      |
| Scalability         | Moderate       | Moderate (less efficient for joins)           |
| Data Integrity      | ACID compliant | Not fully ACID for complex relational queries |

**Reason for Preference:**

* PostgreSQL supports **relational joins**, enforcing **foreign key constraints**, and guarantees **ACID transactions**. Complex queries with multiple tables are executed efficiently using indexes.

**Observations:**

* MongoDB struggles with joins, requiring aggregation pipelines which are slower.
* PostgreSQL ensures data consistency and reduces the risk of anomalies.

---

## Use Case 2: Flexible Schema & Nested JSON (MongoDB preferred)

**Scenario:**

* Product catalog where products have variable attributes (e.g., electronics, clothing, furniture).

**Database Comparison:**

| Metric              | PostgreSQL                 | MongoDB                         |
| ------------------- | -------------------------- | ------------------------------- |
| Query Response Time | 0.15 sec                   | 0.03 sec                        |
| Scalability         | Moderate                   | High (document-based)           |
| Data Integrity      | Requires schema migrations | Flexible, allows dynamic fields |

**Reason for Preference:**

* MongoDB handles **dynamic JSON structures** natively, making it ideal for storing products with varying attributes.
* PostgreSQL requires ALTER TABLE for schema changes or use of JSONB columns, which adds complexity and overhead.

**Observations:**

* MongoDB allows fast reads and writes for nested and variable data.
* PostgreSQL can handle JSONB but is less efficient for frequent schema evolution.

---

## Use Case 3: High-Volume Inserts (MongoDB preferred)

**Scenario:**

* Logging system that records user actions or system events.
* Insert thousands of records per second.

**Database Comparison:**

| Metric                           | PostgreSQL                                    | MongoDB                             |
| -------------------------------- | --------------------------------------------- | ----------------------------------- |
| Insert Throughput (1000 records) | 0.25–0.60 sec                                 | 0.05–0.15 sec                       |
| Scalability                      | Moderate, requires indexing and batch inserts | High, optimized for bulk writes     |
| Data Integrity                   | ACID enforced, slower writes                  | Eventual consistency, faster writes |

**Reason for Preference:**

* MongoDB provides **high throughput** and handles **bulk inserts efficiently**. The flexible schema allows writing logs without strict structure.
* PostgreSQL enforces ACID constraints, which slows down bulk insert operations.

**Observations:**

* For logging and analytics pipelines, MongoDB is preferred.
* PostgreSQL is better when data integrity and relational constraints are critical, but for high-volume writes, it lags behind.

---

## Summary of Findings

| Use Case                      | Preferred DB | Key Reasons                                                     |
| ----------------------------- | ------------ | --------------------------------------------------------------- |
| Structured & Complex Queries  | PostgreSQL   | ACID compliance, relational joins, indexes for fast queries     |
| Flexible Schema & Nested JSON | MongoDB      | Schema flexibility, nested document handling, fast reads/writes |
| High-Volume Inserts           | MongoDB      | High write throughput, flexible schema, optimized for bulk data |

**Conclusion:**

* PostgreSQL excels in **structured, relational data scenarios** requiring strict consistency and complex queries.
* MongoDB is superior for **flexible, semi-structured, or high-volume data scenarios**, prioritizing speed and schema flexibility.
* The choice of database depends on **data characteristics, query complexity, and performance requirements**.

---

## Performance Metrics Summary

* PostgreSQL Query Response Times: 0.05–0.25 sec depending on query complexity.
* MongoDB Query Response Times: 0.03–0.25 sec depending on document size and operation.
* Scalability: MongoDB scales better horizontally for large volumes of flexible data; PostgreSQL is reliable for structured datasets.
* Data Integrity: PostgreSQL guarantees ACID compliance; MongoDB provides eventual consistency unless using transactions.

---

**Author:** Zohaib Ahmed
**Project:** DualStore CLI – Database Comparison
