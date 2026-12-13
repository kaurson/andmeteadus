# Lecture 12: Data sources, BI, architecture, databases, privacy, discrimination, regulations  (source: IDS2023_lecture_12_part_1..7, 11+12+12+9+16+6+5 slides; lecturer Meelis Kull)
**Priority:** Must-know (privacy/anonymization, GDPR rights, ETL vs wrappers); Should-know (BI, architecture levels, SQL ideas); Nice-to-know (file formats, log/XML/Twitter slides)   **Estimated study time:** 60 min

Slide refs: (12.P sN) = part P, printed slide number N. No quiz slides in any part. No mock-exam question touches this topic (grep of mock_exam/*.md found nothing). No homework/practice found.

## One-paragraph summary
End of the pipeline and the "real world" around it: where data comes from (12.1), how business uses it (BI, 12.2), how data is organised and integrated (architecture, 12.3), how relational databases store it (12.4), and the risks of using personal data: privacy and anonymization (12.5), discrimination (12.6) and legal rules (12.7). Expect conceptual questions and a possible by-hand k-anonymity / l-diversity check.

## Key concepts and definitions
**Data sources (12.1)**
- Three source families (12.1 s2): **own data** (files, databases local/cloud, data streams); **Internet** (open, academic, commercial data, web pages); **making new data** (sensors, monitoring, experiments, surveys, crowd-sourcing).
- File types (12.1 s3): text (tabular/CSV, log files, JSON/XML/HTML, database dumps, custom), binary (image/audio/video, database and spreadsheet files, custom), compressed (.gz, .zip ...).
- **Log files** (12.1 s4): created by processes, usually daemons (e.g. web server, DB server). Example slide: web-server log lines with IP, time, request, status, size, referrer, browser.
- JSON/XML/HTML shown as semi-structured text examples (12.1 s5-7). Tweet JSON slide is marked DEPRECATED (old Twitter API).
- **Web scraping vs API** (12.1 s8): large sites discourage screen-scraping and offer **Web Service APIs** instead; this is the "right" way to get online data.
- **Web service** (12.1 s9): software system for interoperable machine-to-machine interaction over a network. Two mechanisms: **SOAP/WSDL** (XML RPC-style messages, request-response cycle, for longer "conversations") and **REST** (stateless, URLs encode state).
- Example (12.1 s10): fetching an XML weather-observation file from a URL (code is an illustration only).

**Business intelligence (12.2)**
- **Business data** = information about people, places, things, business rules and events in relation to operating an organization (s2). **Open data** = freely available to everyone to use and republish without restrictions from copyright, patents or other control (s2).
- **Business intelligence (BI)** = strategies and technologies for business data analysis (s3). Most data management/processing technologies were first developed for BI, so business terms are used generally.
- BI levels (s4):

| Level | Question answered |
|---|---|
| Basic querying and reporting (**OLTP**, OnLine Transaction Processing) | "Tell me what happened" |
| Business analysis (**OLAP**, OnLine Analytical Processing) | "Tell me what happened and why" |
| Data mining | "Tell me something interesting" / "what might happen" |
| Dashboards | "Tell me lots of things, but summarize well" |
- Dashboard slides (s5-6) are just example screenshots (Power BI style).
- Data-management problems in a chain of stores (s7-9): **data duplication** (same data in many systems, same concept defined differently), **heterogeneous sources** (relational DBMS/OLTP, unstructured files such as Word, legacy systems), **lack of support for analysis** (data suited for operational systems: accounting, billing), **bad quality** (missing, imprecise, inconsistent use), **volatility** (data deleted after e.g. 6 months; changes over time, no history).
- Operations and requirements (s10-11): operations = downloading, formatting, importing, storing, updating, transforming, querying, analyzing, reporting, backup, sharing, deletion; requirements = speed, reliability, security, cost. **Data architecture must be chosen to support the operations and satisfy the requirements.**
- Easily confused: s8 uses OLTP in the usual sense ("Relational DBMS, OLTP" as a heterogeneous source), while s4 labels "basic querying and reporting" as OLTP. [outside course material: usually OLTP means transactional day-to-day systems; the slide's usage is the lecture's convention.]

**Data architecture (12.3)**
- Three levels (s2): **conceptual** (what data: sources, entities, relations), **logical** (arrangement: schemas, tables, rows, columns, fields, files), **physical** (implementation: format/DB system/file format, query support, location desktop/server/cloud, storage memory/disk/tape).
- Data come from many sources in different formats/types; some analyses need combining them, so architecture must decide **how data are integrated** (s3).
- **Integration with wrappers** (s4): each source gets a wrapper; a **mediated schema ("virtual database")** sits on top; data stay in the sources [derived from the diagram; the slide gives no text definition of "wrapper"].
- **Integration with data warehouse** (s5): sources -> **ETL** -> **data warehouse** (data copied to one store).
- **ETL = Extract, Transform, Load** (s6-7): extract from source(s); transform at source, sink or in a staging area; load into sink. Sources: file, database, event log, web site, HDFS. Sinks: Python, R, SQLite, RDBMS, NoSQL store, files, HDFS.
- Four example stacks, each as Sources / ETL / Warehouse / BI (s8-11):

| Scale | Sources | ETL | Warehouse | BI/analytics |
|---|---|---|---|---|
| Spreadsheet-level (s8) | web pages, Excel | copy-paste, Zapier | Excel | Excel charts |
| Small / scripting (s9) | web data, spreadsheets, DBs | wget, curl, Python scripts | flat files, basic DB | Python visualisation, basic statistics |
| Enterprise (s10) | company DBs, internal files | Informatica, Talend | Oracle, MS SQL Server | Tableau, Power BI |
| Cloud / big data (s11) | cloud-native DBs, logs, user interactions | Airflow, Spark, Kafka streams | Redshift, BigQuery, Snowflake | real-time dashboards (Grafana, Kibana) |
- Tool names are examples; the idea is "bigger/faster-growing data -> heavier tooling".

**Relational databases (12.4)**
- Relational model: Codd 1970 (Turing Award 1981); used by MySQL, PostgreSQL, Oracle, DB2, SQL Server (s2). Also supports XML (semi-structured).
- **SQL** (s3): **DDL** (Data Definition Language: create/modify/delete relations, constraints, users/security) and **DML** (Data Manipulation Language: queries to find tuples meeting criteria; add/modify/remove tuples). The **DBMS** handles efficient evaluation.
- **Domain/type of each field is specified and enforced by the DBMS** whenever tuples are added or modified (s4).
- Students(sid, name, login, age, gpa) and Enrolled(sid, cid, grade) example tables (s4-5).
- Query ideas (s6-8): insert a tuple; delete all tuples matching a condition; select rows by condition (e.g. age = 18) and/or pick columns; **join** two tables by matching key (S.sid = E.sid) plus a filter (grade = 'B'). Join result in slide: (Jones, Reggae203). SQL syntax itself is not stressed (slides present it as an example).

**Privacy concerns (12.5)**
- Likes on Facebook predict political/religious views, sexual orientation, intelligence/personality, addictive substance use, whether parents stayed together to age 21 (s2; Kosinski et al. 2013).
- **Target case** (s3): model predicted early pregnancy from shopping (unscented lotion, supplements); baby-product ads sent; father complained about his high-school daughter; she was indeed pregnant and had told no one. Lesson: inferred sensitive facts can be revealed by predictions.
- **Digital footprint** (s4): **data footprint** = data the individual knowingly makes public; **data shadow** = data gathered without knowledge, consent or awareness. (2009: average Dutch citizen in 250-500 databases.)
- **Sensitive data** (s5) = data about individuals/organizations that should not be freely disseminated: health, education, finance, demographic, criminal, location, behavior.

**Anonymization (12.5)**
- Basic techniques (s7): replace identifiers with random ones ("Jane Krakowski" -> "Patient6479"); **abstraction** (values -> ranges: date -> season, zip -> state); **cluster and replace by centroid** (ages 21,25,28,27,18 -> 5 individuals with nominal age 24); **remove values** (omit birth date).
- Limits (s8): too coarse for research; **re-identification** = combining multiple datasets to reveal identity; often trivial and possible with high certainty by linking with public non-anonymized data.
- Re-identification examples: Governor Weld (s9, title "Re-identification through linking data: (I) medical records"; visible slide text is only the 87% claim and a Venn diagram: medical data and voter list share ZIP, birth date, sex; the Weld story is in a hidden text layer, not visible on the rendered slide): 87% of US population uniquely identified by birth date + sex + 5-digit ZIP; medical (GIC) data linked to voter list (6 people with his birth date, 3 men, only 1 in his ZIP). Netflix vs named IMDB reviews matched by review date (s10). Four spatiotemporal points identify 90% of individuals; coarse info in all dimensions still gives little anonymity (s11).
- Formal guarantees (s12): re-identification only possible within bounds (e.g. an individual can only be mapped to a set of 50). Four named methods: **k-anonymization, l-diversity, t-closeness, differential privacy**. Only k-anonymity, l-diversity, differential privacy are defined in the slides; **t-closeness is listed but not explained**.
- **k-anonymity** (s13): dataset has k-anonymity if **at least k individuals share the same identifying values** (quasi-identifier values).
- **l-diversity** (s14): individuals sharing the same identifying values have **at least l distinct values of the sensitive attribute**.
- **Differential privacy** (s15): method with mathematical guarantees of anonymity. Problem: removing individual X and comparing aggregates before/after reveals X's sensitive value. Idea: **add noise** to the retrieval process so such comparisons do not reveal the actual value.

**Discrimination concerns (12.6)**
- Profiles built by integrating noisy, partial sources are biased; automatic decisions often black-box; if someone lands on a black-list (e.g. no loan) it is hard to prove discrimination (s2).
- Data come from a society with prejudice; data science can incorporate and reinforce it. **Wrong reasoning: "data science is objective because it is based on numbers"** (s3).
- **Feedback loop** (s4): prejudice (group X commits crime T) -> more police surveillance of X -> more crimes discovered among X -> algorithm learns bias from data -> surveillance continues.
- Kelleher and Tierney quotes (s5): personalization -> preferential treatment for some, marginalization of others; algorithms are "amoral" rather than "objective".

**Data protection regulations (12.7)**
- Two items (s2): **OECD 1980** Eight Principles of Fair Information Practices; **GDPR 2016** (EU General Data Protection Regulation).
- OECD eight principles (s3): **Collection limitation**, **Data quality**, **Purpose specification**, **Use limitation**, **Security safeguards**, **Openness**, **Individual participation**, **Accountability**. Framework idea: protect use: collect for a purpose, use only for authorized purpose, accountability throughout.
- GDPR rights listed (s4): right to **access**; to be **forgotten**; to **data portability** (common machine-readable format); to be **informed** (opt-in, consent freely given not implied); to have information **corrected**; to **restrict processing** (record stays, not used); to **object** (e.g. direct marketing, no exemptions, stop at once); to be **notified** of breach **within 72 hours** of becoming aware.

## Methods / algorithms
**Check k-anonymity and l-diversity by hand** (12.5 s13-14)
- Purpose: measure how well a released table hides individuals.
- Steps: (1) mark quasi-identifier (QI) columns (identifying values) and the sensitive column; (2) group rows with identical QI values; (3) **k = size of the smallest group**; (4) in each group count distinct sensitive values; **l = smallest count**.
- Worked example (slide table, QI = {Race, Birth, Gender, ZIP}, sensitive = Problem, 11 rows): groups: Black/1965/m/0214* = t1,t2 (2 rows; short breath, chest pain -> 2 distinct); Black/1965/f/0213* = t3,t4 (2; hypertension, hypertension -> **1 distinct**); Black/1964/f/0213* = t5,t6 (2; obesity, chest pain -> 2); White/1964/m/0213* = t7-t9 (3; chest pain, obesity, short breath -> 3); White/1967/m/0213* = t10,t11 (2; chest pain, chest pain -> **1**). Smallest group 2 -> **k=2**; smallest distinct count 1 -> **l=1** (as the slides state).
- Why l-diversity matters: with l=1 a group's members all share one diagnosis, so knowing someone is in the group reveals it despite k=2 [derived from definitions; slides do not state this reasoning].
- Strengths/weaknesses: gives a bound instead of hoping; higher k means coarser data (slide 8: limited use for research). [outside course material: how to reach higher k, e.g. generalising ZIP, follows from the abstraction technique on s7.]

**Differential privacy** (conceptual only): not computed by hand in the slides.

## Decision rules and checklists
- Need data from a website -> prefer its **API** (REST/SOAP) over scraping (12.1 s8).
- Data in many sources and analysis needs them combined -> choose **wrappers + mediated schema (virtual DB)** or **ETL + warehouse** (12.3 s4-5). Wrappers leave data in sources; warehouse copies it after transformation [derived from the diagrams].
- BI question type: what happened -> reporting; what and why -> OLAP; interesting/what might happen -> data mining; summary -> dashboard.
- Releasing a dataset with personal data: remove/replace identifiers, abstract values, then **ask: can it be linked with another public dataset?** (birth date + sex + ZIP; review dates; location-time points). Then check k and l.
- Aggregates before/after removing a person leak their value -> differential privacy (noise).
- Before deploying a model on people: are training data biased? is the decision explainable/contestable? is there a feedback loop? (12.6)
- Collecting personal data: purpose disclosed, consent, only that purpose, secure, accountable (OECD); honour GDPR rights.

## Pitfalls and traps
- "Anonymized" does not mean safe: replacing names with IDs still allows re-identification by linking (Weld, Netflix).
- Coarse data in all dimensions is still re-identifiable (12.5 s11).
- k-anonymity alone can leave a group with one sensitive value (l=1 in the slide example).
- "Algorithms are objective because they use numbers" is explicitly wrong (12.6 s3).
- Data shadow (without knowledge) vs data footprint (knowingly public).
- Right to be forgotten vs restrict processing: delete vs keep-but-do-not-use.
- Wrappers vs warehouse: virtual (no copy) vs ETL copy.
- Attributes in a DBMS have enforced types (12.4 s4), but remember Lecture 2: storage type is not the true attribute type.

## Quiz slides with answers
None in these 7 parts (checked the page text; slides are lecture/explanatory only).

## Likely exam questions (6-10)
1. **Define k-anonymity and l-diversity. Give a table-check.** Model answer: A dataset has k-anonymity if at least k individuals share the same identifying (quasi-identifier) values, so k = size of the smallest group of identical QI values. It has l-diversity if each such group has at least l distinct values of the sensitive attribute. In the slide table k=2 but l=1, because groups t3-t4 and t10-t11 have a single diagnosis, so their sensitive value is revealed.
2. **Why is replacing names with random IDs not enough for anonymization?** Model answer: Re-identification links the dataset with other datasets that contain identity. Combination of birth date, sex and ZIP identified 87% of the US population and Governor Weld's records; Netflix reviews were matched to IMDB by date; four spatiotemporal points identify 90% of people.
3. **What is differential privacy and what problem does it solve?** Model answer: Comparing aggregate query results before and after removing individual X reveals X's sensitive attribute. Differential privacy adds noise to the retrieval process so the difference does not reveal the true value, giving a mathematical anonymity guarantee.
4. **Compare data integration with wrappers and with a data warehouse.** Model answer: Wrappers: one per source, queried through a mediated schema (virtual database), data stay in sources. Warehouse: data are extracted, transformed (at source, in staging area or sink) and loaded (ETL) into one warehouse that is then queried and analysed. [Pros/cons beyond the diagrams are outside course material.]
5. **What does ETL stand for and what happens in each step?** Model answer: Extract data from sources (files, DBs, logs, web sites, HDFS), Transform (at source, sink or staging area), Load into the sink (Python, R, SQLite, RDBMS, NoSQL, files, HDFS).
6. **Explain the BI levels and the question each answers.** Model answer: use the table (reporting/OLTP: what happened; OLAP: what and why; data mining: something interesting / what might happen; dashboards: lots of things summarised).
7. **A company wants to predict who will default on loans from integrated data. Name discrimination risks.** Model answer: profiles from noisy partial sources are biased; black-box decisions make discrimination hard to prove; data reflect societal prejudice, so models can reinforce it; "numbers are objective" is wrong; feedback loops (police example) make bias self-confirming. Suggest checking data bias and giving explanations [last part outside course material].
8. **List GDPR rights.** Model answer: access, to be forgotten, data portability, to be informed (opt-in consent), correction, restrict processing, object (stop direct marketing), to be notified of breach within 72 h.
9. **Name the OECD principles and say what "purpose specification" and "use limitation" mean.** Model answer: collection limitation, data quality, purpose specification, use limitation, security safeguards, openness, individual participation, accountability. Purpose specification: disclose purposes before collection and on change. Use limitation: do not use/disclose for other purposes without consent or legal authority.
10. **Distinguish data footprint and data shadow; give an example of sensitive data.** Model answer: footprint = data individual knowingly makes public; shadow = data gathered without knowledge, consent or awareness. Sensitive: health, finance, location, etc.

## Explainer videos [outside course material]
- **REST APIs (web services)**: [What is a REST API?](https://www.youtube.com/watch?v=lsMQRaeKNDk) (IBM Technology).
- **ETL** (start here): [What is ETL (Extract, Transform, Load)?](https://www.youtube.com/watch?v=OW5OgsLpDCQ) (IBM Technology).
- **Data warehouse (vs data lake, data mart)**: [What is a Data Warehouse?](https://www.youtube.com/watch?v=k4tK2ttdSDg) (IBM Technology).
- **k-anonymity** (start here): [k-anonymity explained](https://www.youtube.com/watch?v=Q0DNOIGUzMc) (Security and Privacy Academy).
- **l-diversity**: [L-Diversity explained](https://www.youtube.com/watch?v=GNhb3PcmjmA) (Security and Privacy Academy).
- **Differential privacy (adding noise)**: [Protecting Privacy with MATH](https://www.youtube.com/watch?v=pT19VwBAqKA) (minutephysics, with the US Census).
- **Discrimination and feedback loops**: [The era of blind faith in big data must end](https://www.youtube.com/watch?v=_2u_eHHzRto) (Cathy O'Neil, TED); [How I'm fighting bias in algorithms](https://www.youtube.com/watch?v=UG_X_7g63rY) (Joy Buolamwini, TED).

## Links to other lectures
- Builds on Lecture 2 (attribute types; storage type vs true type) and data cleaning/quality (volatility, missing data in BI problems).
- Clustering lecture: centroid replacement is an anonymization technique (12.5 s7).
- Predictive modelling: Target and Facebook-likes examples show model predictions as privacy risks; bias/feedback-loop links to evaluation and fairness of models.
- Data visualisation: dashboards as BI end product.

## Open questions
- 2023 slides: GDPR slide is a blog-based list (superoffice.com), not the legal text; the 2026 course may have updated slides. [outside course material: GDPR text has since been in force from 2018; the slide says "GDPR 2016" (adoption year). Rights list on slide is the lecture's version.]
- The Tweet JSON slide is marked DEPRECATED (old Twitter API); treat as illustration only.
- Resolved: t-closeness is listed (12.5 s12) and confirmed never defined anywhere in the 7 PDFs; learn the name only.
- l-diversity slide's footer still says "Example of k-anonymity"; the table is the same, only the label l=1 differs.
- Resolved: 12.5 s9 text is garbled only because a hidden text layer (Weld story) overlaps the visible slide; the rendered slide shows just the 87% claim and a Venn diagram (shared: ZIP, birth date, sex). The Weld details are still in the PDF text, so they are course material, but the 87%/Venn is the safe core.
- Resolved: s4 labels "basic querying and reporting" as OLTP; s8 uses OLTP normally for source systems. Use the s4 label if asked about BI levels.
- No practice/homework/mock-exam link found; unknown whether exam asks computation on k-anonymity.
- No quiz slides, so no [stated] answers exist.
