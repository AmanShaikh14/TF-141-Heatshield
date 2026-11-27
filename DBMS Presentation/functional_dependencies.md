# HeatShield: Formal Functional Dependencies & Attribute Closure Analysis

**Course:** Database Management Systems (SC2110) | Total Marks: 20  
**Academic Institution:** MIT Vishwaprayag University (MIT-VPU), Solapur  
**Team:** TF-141 | Backend & Database: Bhavin Shankur (SCFU425014)  
**Dataset:** HeatShield Solapur Urban Heat Island Master Simulation (150,000 Records, 57 Attributes)

---

## 1. Formal Theoretical Definitions

In relational database theory, a **Functional Dependency (FD)** between two sets of attributes $X$ and $Y$ in relation $R$, denoted as:
$$X \rightarrow Y$$
states that the values of attribute set $X$ (the **determinant**) uniquely and unambiguously determine the values of attribute set $Y$ (the **dependent**). Formally, for any two valid tuples $t_1, t_2 \in R$:
$$\text{If } t_1[X] = t_2[X], \text{ then } t_1[Y] = t_2[Y]$$

---

## 2. Classification of Functional Dependencies in HeatShield

### 2.1 Trivial Functional Dependencies
An FD $X \rightarrow Y$ is called **trivial** if and only if $Y \subseteq X$. Trivial dependencies always hold by definition of set inclusion and provide no structural constraint on the data.

#### Concrete Dataset Examples:
1. **$\{\text{location\_id}, \text{location\_name}\} \rightarrow \text{location\_id}$**  
   *Explanation:* Since $\text{location\_id} \in \{\text{location\_id}, \text{location\_name}\}$, knowing both attributes trivially guarantees knowledge of $\text{location\_id}$.
2. **$\{\text{record\_id}, \text{air\_temperature\_c}\} \rightarrow \text{record\_id}$**  
   *Explanation:* The dependent attribute is a subset of the determinant set.
3. **$\{\text{location\_id}, \text{observation\_datetime}\} \rightarrow \text{observation\_datetime}$**  
   *Explanation:* The observation timestamp is an explicit element of the composite set.

---

### 2.2 Non-Trivial Functional Dependencies
An FD $X \rightarrow Y$ is **non-trivial** if $Y \not\subseteq X$, and **completely non-trivial** if $X \cap Y = \emptyset$. Non-trivial dependencies govern the real-world semantic constraints and drive the normalization process.

#### Critical Non-Trivial Dependencies Identified in HeatShield:
1. **$\text{location\_id} \rightarrow \{\text{location\_name}, \text{zone\_type}, \text{city}, \text{state}, \text{country}, \text{latitude}, \text{longitude}, \text{elevation\_m}, \text{population\_density\_per\_km2}, \text{distance\_to\_green\_space\_m}, \text{distance\_to\_water\_m}, \text{cooling\_infrastructure\_present}, \text{vulnerable\_population\_index}\}$**  
   *Determinant:* $\text{location\_id}$  
   *Dependent:* 13 spatial, demographic, and infrastructure attributes.  
   *Proof in Data:* Grouping all 150,000 records by $\text{location\_id}$ reveals `nunique() == 1` across all 13 attributes.

2. **$\text{observation\_date} \rightarrow \{\text{year}, \text{month}, \text{day}, \text{season}\}$**  
   *Determinant:* $\text{observation\_date}$  
   *Dependent:* Calendar components and climatological season.  
   *Proof in Data:* Any specific calendar date strictly maps to a single year, month, day, and Maharashtra climatological season (e.g., `2024-05-15` $\rightarrow$ Year 2024, Month 5, Day 15, Season 'Summer').

3. **$\text{month} \rightarrow \text{season}$**  
   *Determinant:* $\text{month}$ (Integer 1 to 12)  
   *Dependent:* Meteorological season.  
   *Mapping:* Months {3, 4, 5} $\rightarrow$ 'Summer'; {6, 7, 8, 9} $\rightarrow$ 'Monsoon'; {10, 11} $\rightarrow$ 'Post-Monsoon'; {12, 1, 2} $\rightarrow$ 'Winter'.

4. **$\text{location\_id} \rightarrow \{\text{base\_impervious\_surface\_pct}, \text{base\_building\_density\_index}, \text{base\_road\_density\_km\_per\_km2}, \text{surface\_albedo}\}$**  
   *Determinant:* $\text{location\_id}$  
   *Dependent:* Fixed morphological land cover baseline characteristics.

---

### 2.3 Full Functional Dependencies
In a relation with a candidate key $K$, a non-prime attribute $A$ is **fully functionally dependent** on $K$ ($K \rightarrow A$) if $A$ is functionally dependent on $K$, but not dependent on any proper subset of $K$. That is, for every attribute $B \in K$:
$$(K - \{B\}) \not\rightarrow A$$

#### Examples in HeatShield:
Let the natural composite candidate key of the observational data be:
$$K = \{\text{location\_id}, \text{observation\_datetime}\}$$
1. **$\{\text{location\_id}, \text{observation\_datetime}\} \rightarrow \text{air\_temperature\_c}$**  
   - $\text{location\_id} \not\rightarrow \text{air\_temperature\_c}$ (temperature changes continuously over time at a location).  
   - $\text{observation\_datetime} \not\rightarrow \text{air\_temperature\_c}$ (temperature varies simultaneously across different locations in Solapur at the same hour).  
   - Therefore, $\text{air\_temperature\_c}$ is **fully functionally dependent** on the full composite key.
2. **$\{\text{location\_id}, \text{observation\_datetime}\} \rightarrow \text{land\_surface\_temperature\_c}$**
3. **$\{\text{location\_id}, \text{observation\_datetime}\} \rightarrow \text{urban\_heat\_island\_intensity\_c}$**
4. **$\{\text{location\_id}, \text{observation\_datetime}\} \rightarrow \text{cooling\_priority\_score}$**

---

### 2.4 Partial Dependencies (The Cause of 2NF Violation)
A non-prime attribute $A$ has a **partial dependency** on a composite candidate key $K$ if $A$ is functionally dependent on a **proper subset** of $K$:
$$\exists X \subset K \text{ such that } X \rightarrow A$$

#### Critical Partial Dependencies in Unnormalized HeatShield (UNF):
Composite Candidate Key: $K = \{\text{location\_id}, \text{observation\_datetime}\}$
1. **$\text{location\_id} \rightarrow \text{latitude}, \text{longitude}$**  
   *Analysis:* Latitude and longitude depend solely on $\text{location\_id}$ and are completely independent of $\text{observation\_datetime}$. Because $\{\text{location\_id}\} \subset K$, this represents a direct **partial dependency**.
2. **$\text{location\_id} \rightarrow \text{population\_density\_per\_km2}$**  
   *Analysis:* Depends only on the location part of the composite key.
3. **$\text{location\_id} \rightarrow \text{distance\_to\_green\_space\_m}, \text{distance\_to\_water\_m}$**  
   *Analysis:* Static spatial distance attributes depend only on $\text{location\_id}$.
4. **$\text{observation\_datetime} \rightarrow \text{year}, \text{month}, \text{day}, \text{season}$**  
   *Analysis:* Calendar and seasonal attributes depend solely on the temporal attribute $\text{observation\_datetime}$, not on which location is being observed.

> [!IMPORTANT]
> **Normalization Impact:** The presence of these partial dependencies violates **Second Normal Form (2NF)**. They necessitate decomposing the master relation by extracting $\text{location\_id}$ and its dependent attributes into the separate `locations` table!

---

### 2.5 Transitive Dependencies (The Cause of 3NF Violation)
In a relation $R$ with candidate key $K$, a functional dependency $X \rightarrow Z$ is a **transitive dependency** if:
$$K \rightarrow X, \quad X \not\rightarrow K, \quad \text{and } X \rightarrow Z$$
where $X$ and $Z$ are non-prime attributes. In simple terms: a non-key attribute determines another non-key attribute.

#### Critical Transitive Dependencies in HeatShield:
1. **$\text{record\_id} \rightarrow \text{location\_id} \rightarrow \text{zone\_type}$**  
   - $\text{record\_id} \rightarrow \text{location\_id}$ (Each observation record occurs at a known location).  
   - $\text{location\_id} \not\rightarrow \text{record\_id}$ (A location has 1,500 different records).  
   - $\text{location\_id} \rightarrow \text{zone\_type}$ (A location has a fixed urban zone).  
   - *Result:* $\text{record\_id} \rightarrow \text{zone\_type}$ is a transitive dependency mediated by non-key attribute $\text{location\_id}$.
2. **$\text{record\_id} \rightarrow \text{observation\_datetime} \rightarrow \text{month} \rightarrow \text{season}$**  
   - Calendar month determines climatological season independently of the observation record ID.
3. **$\text{record\_id} \rightarrow \text{location\_id} \rightarrow \{\text{base\_impervious\_surface\_pct}, \text{surface\_albedo}\}$**  
   - Physical morphological land cover properties depend on the monitoring location, creating a transitive dependency in the observation relation.

> [!IMPORTANT]
> **Normalization Impact:** Transitive dependencies violate **Third Normal Form (3NF)**. Decomposing these attributes into independent dimensional baselines (`locations` and `land_cover`) eliminates transitive redundancy and guarantees 3NF.

---

## 3. Rigorous Attribute Closure Algorithm ($X^+$)

To formally prove that an attribute set $X$ is a **Superkey** or **Candidate Key**, we compute the **Attribute Closure** $X^+$ with respect to the set of functional dependencies $F$.

### Algorithm: Attribute Closure Computation
```text
Input:  A set of attributes X, and a set of functional dependencies F.
Output: The attribute closure X+ under F.

Step 1: Set Closure := X
Step 2: Repeat until no further attributes can be added:
        For each functional dependency (Y -> Z) in F:
            If Y is a subset of Closure:
                Set Closure := Closure UNION Z
Step 3: Output Closure
```

---

### Calculation 1: Attribute Closure of Surrogate Key $\{\text{record\_id}\}$
Let $X = \{\text{record\_id}\}$.
- **Iteration 1:**  
  Apply $\text{record\_id} \rightarrow \{\text{location\_id}, \text{observation\_datetime}, \text{air\_temperature\_c}, \dots, \text{cooling\_priority\_score}\}$  
  $\text{Closure}^{(1)} = \{\text{record\_id}, \text{location\_id}, \text{observation\_datetime}, \text{all 55 observation attributes}\}$
- **Iteration 2:**  
  Since $\text{location\_id} \in \text{Closure}^{(1)}$, apply $\text{location\_id} \rightarrow \{\text{location\_name}, \text{zone\_type}, \text{latitude}, \text{longitude}, \dots\}$  
  $\text{Closure}^{(2)} = \text{Closure}^{(1)} \cup \{\text{all 14 station attributes}\}$
- **Iteration 3:**  
  Since $\text{observation\_datetime} \in \text{Closure}^{(2)}$, apply $\text{observation\_datetime} \rightarrow \{\text{observation\_date}, \text{year}, \text{month}, \text{day}, \text{season}\}$  
  $\text{Closure}^{(3)} = \text{Closure}^{(2)} \cup \{\text{all calendar attributes}\}$

$$\{\text{record\_id}\}^+ = \text{All 57 Attributes of the Master Relation } R$$

**Conclusion:** Because $\{\text{record\_id}\}^+$ contains all 57 attributes, and no proper subset of $\{\text{record\_id}\}$ can be non-empty (it is a single attribute), **$\text{record\_id}$ is a minimal Superkey and a valid Candidate Key**.

---

### Calculation 2: Attribute Closure of Natural Composite Set $\{\text{location\_id}, \text{observation\_datetime}\}$
Let $X = \{\text{location\_id}, \text{observation\_datetime}\}$.
- **Iteration 1:**  
  $\text{Closure}^{(0)} = \{\text{location\_id}, \text{observation\_datetime}\}$
- **Iteration 2:**  
  Apply $\text{location\_id} \rightarrow \{\text{location\_name}, \text{zone\_type}, \text{city}, \text{state}, \text{country}, \text{latitude}, \text{longitude}, \text{elevation\_m}, \text{population\_density\_per\_km2}, \text{distance\_to\_green\_space\_m}, \text{distance\_to\_water\_m}, \text{cooling\_infrastructure\_present}, \text{cooling\_infrastructure\_type}, \text{vulnerable\_population\_index}\}$  
  $\text{Closure}^{(1)} = \{\text{location\_id}, \text{observation\_datetime}, \text{14 spatial attributes}\}$
- **Iteration 3:**  
  Apply $\text{observation\_datetime} \rightarrow \{\text{observation\_date}, \text{year}, \text{month}, \text{day}, \text{season}\}$  
  $\text{Closure}^{(2)} = \text{Closure}^{(1)} \cup \{\text{5 temporal attributes}\}$
- **Iteration 4:**  
  Apply $\{\text{location\_id}, \text{observation\_datetime}\} \rightarrow \{\text{record\_id}, \text{air\_temperature\_c}, \dots, \text{cooling\_priority\_score}\}$  
  $\text{Closure}^{(3)} = \text{All 57 Attributes of } R$

$$\{\text{location\_id}, \text{observation\_datetime}\}^+ = \text{All 57 Attributes of } R$$

#### Minimality Check (Candidate Key Verification):
1. **Test Subset 1:** $\{\text{location\_id}\}^+$  
   $\{\text{location\_id}\}^+ = \{\text{location\_id}, \text{location\_name}, \dots, \text{vulnerable\_population\_index}, \text{base land cover attributes}\}$  
   $\{\text{location\_id}\}^+ \neq R$ (Missing all time-varying temperatures, dates, and risk scores).
2. **Test Subset 2:** $\{\text{observation\_datetime}\}^+$  
   $\{\text{observation\_datetime}\}^+ = \{\text{observation\_datetime}, \text{observation\_date}, \text{year}, \text{month}, \text{day}, \text{season}\}$  
   $\{\text{observation\_datetime}\}^+ \neq R$ (Missing all station locations and spatial attributes).

**Conclusion:** Neither proper subset is a superkey. Therefore, **$\{\text{location\_id}, \text{observation\_datetime}\}$ is a minimal Superkey, proving it is a mathematically valid Natural Composite Candidate Key**.

---

## 4. Summary Table of Candidate Keys & Relational Roles

| Attribute Set | Type of Key | Minimality Verified? | Role in Normalized Database |
|---|---|---|---|
| `record_id` | Surrogate Candidate Key | Yes (Atomic attribute) | Chosen as **Primary Key** for `weather_observations`, and Foreign Key for fact extension tables. |
| `(location_id, observation_datetime)` | Natural Composite Candidate Key | Yes (Proved via closure) | Enforced as **`UNIQUE KEY`** in `weather_observations` to prevent duplicate panel timestamps. |
| `location_id` | Dimension Candidate Key | Yes (Unique across stations) | Chosen as **Primary Key** for `locations` and `land_cover`. |
| `location_name` | Alternate Key | Yes (100 unique names) | Enforced as **`UNIQUE KEY`** in `locations`. |
