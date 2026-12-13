# Lecture 12 cheat-sheet candidates

1. **(Must) k-anonymity / l-diversity by hand.** Group rows by identical QI values. k = smallest group size. l = smallest number of distinct sensitive values in a group. Slide example: k=2, l=1. (12.5 s13-14)
2. **(Must) Definitions.** k-anon: at least k individuals share the same identifying values. l-div: group has at least l distinct sensitive values. t-closeness listed, not defined.
3. **(Must) Differential privacy.** Problem: aggregates before/after removing X reveal X. Fix: add noise to retrieval. (12.5 s15)
4. **(Must) Anonymization techniques + weakness.** Random IDs; abstraction (ranges); centroid; remove values. Weakness: re-identification by linking (87% by birth date + sex + ZIP; 4 spatiotemporal points = 90%; Netflix/IMDB by date).
5. **(Must) GDPR rights (8).** Access; forgotten; portability; informed (opt-in); correction; restrict processing (keep but not use); object (marketing, stop at once); breach notice within 72 h.
6. **(Must) OECD 1980 principles (8).** Collection limitation, data quality, purpose specification, use limitation, security safeguards, openness, individual participation, accountability.
7. **(Must) Wrappers vs warehouse.** Wrappers + mediated schema = virtual DB, data stay at sources. Sources -> ETL -> warehouse = copy. ETL = Extract, Transform (at source/sink/staging), Load.
8. **(Should) BI levels.** Reporting (OLTP): what happened. OLAP: what and why. Data mining: something interesting / what might happen. Dashboard: summarise lots.
9. **(Should) Architecture levels.** Conceptual (what data), logical (schemas/tables/files), physical (format, query support, location, storage).
10. **(Should) BI data problems.** Duplication, heterogeneous sources, no analysis support, bad quality, volatility.
11. **(Should) Discrimination.** Data reflect prejudice; "numbers = objective" is wrong; feedback loop prejudice -> surveillance -> more detected cases; black-box decisions hard to contest.
12. **(Should) Data footprint (knowingly public) vs data shadow (without knowledge/consent).**
13. **(Nice) DDL (define relations, constraints) vs DML (queries, insert/delete); DBMS enforces field types; join matches on key.**
14. **(Nice) Web data: use API (SOAP = XML RPC, REST = stateless URLs) rather than scraping.**
