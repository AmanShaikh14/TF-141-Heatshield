# HeatShield: Comprehensive DBMS Viva Examination Preparation Guide

**Course:** Database Management Systems (SC2110) | Total Marks: 20  
**Academic Institution:** MIT Vishwaprayag University (MIT-VPU), Solapur  
**Team:** TF-141 | Backend & Database Lead: Bhavin Shankur (SCFU425014)  
**Total Questions:** 56 Rigorous, Oral Examination-Ready Questions & Answers

---

## SECTION A: DATABASE & RDBMS BASICS (Questions 1 to 8)

### Q1: What is a Database Management System (DBMS)?
**Answer:** A DBMS is system software that enables users to define, create, maintain, and control access to structured data. It acts as an intermediary between user applications and the physical storage, providing data abstraction, concurrency control, transaction management, and crash recovery.

### Q2: How does an RDBMS differ from a traditional DBMS?
**Answer:** A traditional DBMS stores data as files or hierarchical structures with limited relational constraints. A Relational DBMS (RDBMS) organizes data into two-dimensional tables (relations) comprising rows and columns, enforces formal relational integrity constraints (Primary and Foreign Keys), and provides mathematical relational algebra querying via SQL.

### Q3: What is the difference between a Relation, a Tuple, and an Attribute?
**Answer:**
- **Relation (Table):** A set of tuples sharing the same schema.
- **Tuple (Record / Row):** A single entity instance containing values for each attribute.
- **Attribute (Column / Field):** A named property or characteristic describing the entity (e.g., `air_temperature_c`).

### Q4: What are the ACID properties in database transactions?
**Answer:**
- **Atomicity:** All operations in a transaction succeed together, or all fail and roll back ("all or nothing").
- **Consistency:** Transactions transition the database from one valid state to another, satisfying all declarative constraints.
- **Isolation:** Concurrent transactions execute without interfering with one another.
- **Durability:** Once committed, transaction updates persist permanently on non-volatile disk even if a power failure occurs.

### Q5: What is Data Redundancy, and why is it problematic?
**Answer:** Data redundancy is the unnecessary duplication of the same data across multiple records. It wastes storage space, degrades query throughput, and causes data inconsistency through update, insertion, and deletion anomalies.

### Q6: What is Referential Integrity?
**Answer:** Referential integrity is a relational database rule stating that any foreign key value in a child table must either match an existing primary key value in the referenced parent table or be `NULL`. It prevents "orphaned" child records.

### Q7: What are Integrity Constraints? Name the five common types.
**Answer:** Constraints are declarative rules enforced by the RDBMS engine on table data:
1. `PRIMARY KEY`: Uniquely identifies each record and forbids nulls.
2. `FOREIGN KEY`: Enforces parent-child referential validity.
3. `NOT NULL`: Forbids missing values in required fields.
4. `UNIQUE`: Ensures all column values in a table are distinct.
5. `CHECK`: Validates that attribute values satisfy a boolean predicate expression.

### Q8: What is the difference between DDL, DML, DCL, and TCL?
**Answer:**
- **DDL (Data Definition Language):** Defines schema structures (`CREATE`, `ALTER`, `DROP`, `TRUNCATE`).
- **DML (Data Manipulation Language):** Manipulates data rows (`INSERT`, `UPDATE`, `DELETE`, `SELECT`).
- **DCL (Data Control Language):** Manages user privileges and permissions (`GRANT`, `REVOKE`).
- **TCL (Transaction Control Language):** Manages atomic transactions (`COMMIT`, `ROLLBACK`, `SAVEPOINT`).

---

## SECTION B: ENTITY-RELATIONSHIP (ER) MODEL (Questions 9 to 16)

### Q9: What is an Entity and an Entity Set?
**Answer:** An **Entity** is a distinct real-world object or concept that can be uniquely identified (e.g., Monitoring Station `SOL-LOC-001`). An **Entity Set** is a collection of similar entities sharing identical attributes (e.g., the set of all 100 `LOCATIONS`).

### Q10: What are the different types of attributes in an ER diagram?
**Answer:**
1. **Simple / Atomic:** Cannot be divided (e.g., `elevation_m`).
2. **Composite:** Can be divided into smaller sub-parts (e.g., `observation_datetime` into date and time).
3. **Single-valued:** Holds exactly one value per entity (e.g., `location_id`).
4. **Multivalued:** Can hold multiple values (e.g., multiple phone numbers; eliminated during 1NF).
5. **Derived:** Computed from another attribute (e.g., `surface_air_delta = LST - Air_Temp`).

### Q11: What is the difference between a Strong Entity and a Weak Entity?
**Answer:**
- **Strong Entity:** Possesses a primary key of its own and can exist independently without relying on another table (e.g., `locations`).
- **Weak Entity:** Does not possess sufficient attributes to form a primary key of its own; it depends on an identifying strong owner entity and is identified via a partial discriminator and foreign key.

### Q12: What is Relationship Cardinality (Mapping Cardinality)?
**Answer:** Cardinality specifies the number of entity instances of one entity set that can be associated with entity instances of another set:
- **One-to-One (1:1):** E.g., `LOCATIONS` to `LAND_COVER`.
- **One-to-Many (1:N):** E.g., `LOCATIONS` to `WEATHER_OBSERVATIONS`.
- **Many-to-Many (M:N):** E.g., `STUDENTS` to `COURSES`.

### Q13: What is Participation Constraint? Distinguish between Total and Partial.
**Answer:**
- **Total Participation (Existence Dependency):** Every entity in the entity set must participate in at least one relationship instance (represented by a double line in Chen ER notation). E.g., every `LAND_COVER` row must belong to an existing location.
- **Partial Participation:** Some entities may not participate in the relationship. E.g., not every location has an active deployed cooling infrastructure asset.

### Q14: How is a 1:1 relationship represented in physical SQL tables?
**Answer:** By placing the primary key of the parent table as both the Primary Key and Foreign Key in the child table (e.g., `land_cover.location_id PK, FK -> locations.location_id`), or by placing a unique foreign key in one of the relations.

### Q15: How is a 1:N relationship represented in physical SQL tables?
**Answer:** By placing the primary key of the "One" side entity as a foreign key column inside the "Many" side table (e.g., `locations.location_id` placed as an FK inside `weather_observations`).

### Q16: How is an M:N relationship implemented in a relational database?
**Answer:** By creating a separate **Associative / Junction Table** containing the primary keys of both participating entities as a composite primary key, along with any relationship attributes.

---

## SECTION C: RELATIONAL KEYS (Questions 17 to 24)

### Q17: What is a Superkey?
**Answer:** A Superkey is any set of one or more attributes that, taken collectively, allows us to uniquely identify a tuple within a relation. A superkey may contain extraneous attributes.

### Q18: What is a Candidate Key?
**Answer:** A Candidate Key is a **minimal Superkey**—meaning no proper subset of the attribute set is itself a superkey. It contains only the minimum attributes required for unique tuple identification.

### Q19: What is a Primary Key?
**Answer:** A Primary Key is the specific candidate key selected by the database architect to uniquely identify tuples in a table. It strictly enforces uniqueness and forbids `NULL` values.

### Q20: What is an Alternate Key?
**Answer:** An Alternate Key (Secondary Key) is any candidate key of a relation that was not chosen as the primary key. In HeatShield, `location_name` is an alternate key for `locations` and is enforced using a `UNIQUE` constraint.

### Q21: What is a Composite Key?
**Answer:** A Composite Key is a candidate or primary key composed of two or more attributes working together to guarantee uniqueness when no single attribute suffices (e.g., `(location_id, observation_datetime)` in observation panel data).

### Q22: What is a Surrogate Key? Why is it used?
**Answer:** A Surrogate Key is an artificial, system-generated unique identifier (such as an auto-incrementing integer or formatted string like `HS-2021-0000001`) that has no intrinsic business meaning. It is used to simplify foreign key joins, improve index performance, and shield database references from volatile business keys.

### Q23: Can a relation have multiple Candidate Keys?
**Answer:** Yes. A table can possess multiple candidate keys, but exactly **one** is chosen as the Primary Key, while the remaining candidate keys become Alternate Keys protected by `UNIQUE` constraints.

### Q24: What is the difference between a Primary Key and a Unique Constraint?
**Answer:**
1. A table can have only **one** Primary Key, but **multiple** Unique constraints.
2. A Primary Key column strictly forbids `NULL` values. A Unique constraint allows `NULL` values (depending on RDBMS dialect; MySQL allows multiple `NULL`s in unique columns, but standard columns can be declared `NOT NULL UNIQUE`).

---

## SECTION D: FUNCTIONAL DEPENDENCIES (Questions 25 to 32)

### Q25: What is a Functional Dependency ($X \rightarrow Y$)?
**Answer:** A functional dependency is a formal integrity constraint between two attribute sets $X$ and $Y$ in relation $R$, stating that whenever two tuples agree on the values of attribute set $X$ (the determinant), they must also agree on the values of attribute set $Y$ (the dependent).

### Q26: What is a Determinant in a Functional Dependency?
**Answer:** The determinant is the attribute set on the left-hand side of the arrow ($X$ in $X \rightarrow Y$) that uniquely decides the value of the right-hand attribute set.

### Q27: What is a Trivial Functional Dependency? Give an example.
**Answer:** An FD $X \rightarrow Y$ is trivial if $Y$ is a subset of $X$ ($Y \subseteq X$).  
*Example from HeatShield:* $\{\text{location\_id}, \text{location\_name}\} \rightarrow \text{location\_id}$.

### Q28: What is a Non-Trivial Functional Dependency? Give an example.
**Answer:** An FD $X \rightarrow Y$ is non-trivial if $Y$ is not a subset of $X$ ($Y \not\subseteq X$).  
*Example from HeatShield:* $\text{location\_id} \rightarrow \text{latitude}, \text{longitude}, \text{population\_density\_per\_km2}$.

### Q29: What is a Full Functional Dependency?
**Answer:** A functional dependency $X \rightarrow Y$ is full if removing any single attribute from $X$ causes the dependency to no longer hold ($Y$ depends on the entire determinant set, not a subset).

### Q30: What is a Partial Dependency? Why is it harmful?
**Answer:** A partial dependency occurs when a non-prime attribute depends on only a **proper subset** of a composite candidate key. It violates **2NF** and causes update, insertion, and deletion anomalies because the subset values are repeated across different composite instances.

### Q31: What is a Transitive Dependency? Why is it harmful?
**Answer:** A transitive dependency occurs when a non-prime attribute depends on another non-prime attribute rather than directly on a candidate key ($K \rightarrow X$ and $X \rightarrow Y$, where $X$ is not a superkey). It violates **3NF** and causes data redundancy.

### Q32: What is Attribute Closure ($X^+$) and why is it calculated?
**Answer:** The attribute closure $X^+$ is the complete set of all attributes functionally determined by attribute set $X$ under a set of functional dependencies $F$. It is used to systematically test whether $X$ is a Superkey or Candidate Key, and to verify dependency preservation during normalization.

---

## SECTION E: NORMALIZATION & ANOMALIES (Questions 33 to 40)

### Q33: What is Database Normalization?
**Answer:** Normalization is the systematic decomposition of complex, unnormalized database relations into smaller, well-structured relations to eliminate redundancy and avoid operational anomalies without loss of information.

### Q34: What is First Normal Form (1NF)?
**Answer:** A relation is in 1NF if every attribute domain contains only atomic (indivisible) values, there are no repeating groups or arrays within columns, and each tuple is uniquely identifiable.

### Q35: What is Second Normal Form (2NF)?
**Answer:** A relation is in 2NF if it is in 1NF and **every non-prime attribute is fully functionally dependent on every candidate key** (i.e., no partial dependencies on composite keys).

### Q36: What is Third Normal Form (3NF)?
**Answer:** A relation is in 3NF if it is in 2NF and **no non-prime attribute is transitively dependent on any candidate key**. Alternatively, for every non-trivial FD $X \rightarrow Y$, either $X$ is a superkey, or $Y$ is a prime attribute.

### Q37: What is Boyce-Codd Normal Form (BCNF)?
**Answer:** A relation is in BCNF if and only if **for every non-trivial functional dependency $X \rightarrow Y$, the determinant $X$ is a Superkey**. BCNF is strictly stronger than 3NF because it does not allow the exception where $Y$ is a prime attribute.

### Q38: What is Lossless-Join Decomposition?
**Answer:** A decomposition of relation $R$ into $R_1$ and $R_2$ is lossless-join if joining $R_1$ and $R_2$ on their shared attribute produces the exact original relation $R$ without generating spurious (fake) tuples:
$$R_1 \bowtie R_2 = R$$
*Condition:* $R_1 \cap R_2 \rightarrow R_1$ OR $R_1 \cap R_2 \rightarrow R_2$.

### Q39: What is Dependency Preservation?
**Answer:** A decomposition preserves dependencies if the union of functional dependencies in the decomposed relations logically implies all functional dependencies of the original relation.

### Q40: Can a table be in 3NF but not in BCNF?
**Answer:** Yes. This occurs when a relation possesses **overlapping composite candidate keys**, and a non-trivial functional dependency exists where the determinant is a non-superkey prime attribute.

---

## SECTION F: SQL QUERIES & ENGINE PERFORMANCE (Questions 41 to 48)

### Q41: What is the logical execution order of an SQL SELECT query?
**Answer:**
1. `FROM` (table retrieval and joins)
2. `WHERE` (row-level filtering)
3. `GROUP BY` (aggregating into groups)
4. `HAVING` (filtering grouped rows)
5. `SELECT` (evaluating expressions and projections)
6. `DISTINCT` (eliminating duplicates)
7. `ORDER BY` (sorting output)
8. `LIMIT` / `OFFSET` (row pagination)

### Q42: What is the difference between WHERE and HAVING clauses?
**Answer:**
- `WHERE` filters individual rows **before** aggregation and grouping occur. It cannot contain aggregate functions (`AVG()`, `COUNT()`).
- `HAVING` filters grouped rows **after** aggregation has taken place. It is used with aggregate functions (e.g., `HAVING AVG(air_temp) > 40`).

### Q43: What is the difference between INNER JOIN, LEFT JOIN, and RIGHT JOIN?
**Answer:**
- **INNER JOIN:** Returns only rows with matching join keys in both tables.
- **LEFT JOIN:** Returns all rows from the left table, plus matched rows from the right table (unmatched right columns return `NULL`).
- **RIGHT JOIN:** Returns all rows from the right table, plus matched rows from the left table.

### Q44: What is a Correlated Subquery?
**Answer:** A subquery that references columns from the outer query. It cannot be executed independently; the inner query executes repeatedly, once for each candidate row processed by the outer query.

### Q45: What is a Database Index? How does a B-tree index work?
**Answer:** An index is an auxiliary data structure (typically a balanced B-tree) that allows the database engine to find specific rows in $O(\log N)$ time without scanning every row in the table (Full Table Scan).

### Q46: What is a Database View? What are its advantages?
**Answer:** A view is a virtual table defined by an underlying stored SQL query. It does not store physical data itself (unless materialized). Advantages include: security (restricting access to specific columns), query simplification, and abstraction of complex multi-table joins.

### Q47: What is a Window Function in SQL? How does DENSE_RANK() work?
**Answer:** A window function performs a calculation across a set of table rows related to the current row without collapsing them into a single row like `GROUP BY`. `DENSE_RANK()` assigns ranks ordered by an expression, with consecutive ranks having no gaps even in the presence of tied values.

### Q48: Why is MySQL InnoDB preferred over MyISAM?
**Answer:** InnoDB supports ACID transactions, row-level locking (high concurrency), foreign key referential integrity constraints, and automatic crash recovery via write-ahead logging (redo log). MyISAM only supports table-level locking and lacks transaction and foreign key support.

---

## SECTION G: HEATSHIELD PROJECT-SPECIFIC DEFENSE (Questions 49 to 56)

### Q49: Why does HeatShield need a relational database instead of storing everything in CSV files?
**Answer:** Flat CSV files cannot enforce primary or foreign key constraints, permit severe data duplication (the 100 stations' metadata was repeated 1,500 times), suffer from insertion and deletion anomalies, and require loading the entire 66 MB file into RAM for every simple query. The MySQL relational database ensures ACID compliance, enables indexed sub-second queries, and guarantees referential integrity.

### Q50: Why did you decompose the 57-column master simulation into 6 tables?
**Answer:** 
1. `locations`: Isolates immutable spatial and demographic station dimensions (100 rows).
2. `land_cover`: Stores morphological and albedo baseline averages (100 rows).
3. `weather_observations`: Captures pure in-situ atmospheric facts (150,000 rows).
4. `surface_observations`: Houses satellite remote sensing LST and spectral indices (150,000 rows).
5. `heat_assessments`: Tracks public health exposure metrics and risk categories (150,000 rows).
6. `interventions`: Manages municipal cooling priority scores and action plans (150,000 rows).  
This decomposition achieves **BCNF**, eliminates partial and transitive dependencies, and prevents wide-row performance degradation.

### Q51: What is the primary key of `weather_observations`, and why was it chosen?
**Answer:** The primary key is `record_id` (a surrogate key, e.g., `HS-2021-0000001`). It was chosen because single-attribute keys optimize B-tree index traversal and simplify foreign key joins with child fact tables. We simultaneously enforced `(location_id, observation_datetime)` with a `UNIQUE` constraint to protect the natural composite candidate key.

### Q52: How did you handle the 150,000 rows during database loading?
**Answer:** We implemented a two-pronged strategy:
1. Native MySQL `LOAD DATA LOCAL INFILE` in `data.sql` for high-speed direct disk streaming.
2. A Python automated ETL script (`scripts/import_dataset.py`) using parameterized chunked batch inserts (5,000 rows per batch) with transaction commits, which bypasses Windows security restrictions and completes in ~20 seconds.

### Q53: Why are foreign keys in `surface_observations`, `heat_assessments`, and `interventions` configured with `ON DELETE CASCADE`?
**Answer:** Because these three tables represent 1:1 fact extension tables of `weather_observations`. If an invalid weather record is deleted, its co-registered satellite and assessment facts have no independent meaning and must be cascaded to maintain database cleanliness.

### Q54: How did you verify the database after data ingestion?
**Answer:** We executed `verification.sql` and `scripts/validate_dataset.py`, which run 24 automated SQL checks verifying:
- Exactly 100 stations in `locations` and `land_cover`.
- Exactly 150,000 rows across all four fact tables.
- Zero duplicate primary keys.
- Zero orphaned foreign key references.
- Coordinates bounded strictly within Solapur's geographic box (17.50°–17.85°N, 75.75°–76.10°E).
- Temperatures satisfying `min <= air <= max`.
- Zero unexpected nulls.

### Q55: What were the main database design challenges encountered?
**Answer:**
1. Identifying partial dependencies within the large 57-column flat CSV.
2. Handling conditional nullability for `cooling_infrastructure_type` (which is properly `NULL` only when `cooling_infrastructure_present` is `FALSE`).
3. Managing multi-table JOIN performance across 150,000 records, resolved by creating composite B-tree indexes on `(location_id, observation_datetime)` and categorical attributes.

### Q56: What did each member of Team TF-141 contribute?
**Answer:**
- **Bhavin Shankur (SCFU425014):** Database Architecture, Normalization proofs (UNF to BCNF), MySQL DDL (`schema.sql`), Data ETL scripts (`prepare_dataset.py`, `import_dataset.py`), Query suite (`queries.sql`), and Verification (`verification.sql`).
- **Aman Shaikh (SCFU425013):** Exploratory Data Analysis & Visualization (EDADV), statistical validation, data quality profiling, and correlation analysis.
- **Furqan Bagwan (SCFU425004):** Frontend user interface, interactive React dashboard, and map visualization.
