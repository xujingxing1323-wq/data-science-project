# Macao school-type resources

XU ZHAOHENG · CISC7204 Class L, Team 05

How did pupil concentration and staffing change across Macao’s four formal-education school types between 2021/22 and 2025/26? This personal project repository reproduces the school-type component of RQ3. The semester project also studied enrolment timing, expenditure and cohort scenarios. [Team analysis](https://github.com/aungminnkhant94/cisc7204-team05-macao-education) · [Portfolio](https://xujingxing1323-wq.github.io/data-science-portfolio/)

## Results

- Pre-primary pupil HHI declined from 7,476 to 7,026 points, a decline of 450 points after rounding the endpoints.
- In free-private schools, pre-primary pupils per teacher declined from 13.01 to about 11.1. Secondary moved from about 10.4 to 10.9.
- HHI aggregates shares across school types. These data cannot measure concentration among individual schools or establish a causal change in staffing. Teacher counts are headcounts.

![Pupil HHI by education stage](school-type-hhi.png)

![Pupils per teacher in free-private schools](pupils-per-teacher.png)

## Data and use conditions

The Macao Education and Youth Development Bureau publishes the underlying formal-education aggregates. The 60-record input contains school-year start, education stage, school type, pupil count, class count and teacher headcount. The analysis retrieves the aggregate snapshot recorded by Team 05 at the pinned revision below. Credit DSEDJ when using its figures and follow the publisher's applicable conditions. A separate redistribution license for the compiled CSV has not been confirmed. This repository publishes derived tables and figures using attribution and retrieves the existing input on demand.

- [DSEDJ student and class tables ST001A and ST002A](https://appl.dsedj.gov.mo/edustat/edu/stat_d/content.jsp?contentpage=content_stat.jsp&lang=e&levelindex=1&sid=&yearopt=1)
- [DSEDJ teaching staff table TE001E](https://appl.dsedj.gov.mo/edustat/edu/stat_d/content.jsp?contentpage=content_stat.jsp&lang=e&levelindex=2&sid=&yearopt=1)
- [Pinned Team 05 data directory](https://github.com/aungminnkhant94/cisc7204-team05-macao-education/tree/a6e1828c86734d4ab60e1acfc83b2af6e8b4dd5b/data)

## Method and reproduction

Use Python 3.14, a clean environment and internet access. Run these commands in this directory.

```text
python -m pip install -r requirements.txt
python analysis.py
```

For each school-year and stage, HHI is 10,000 times the sum of squared type shares. Equal shares across four types give 2,500 points. The staffing ratio divides pupils by teachers within a school type. The script writes the two figures and their companion CSV tables to this directory.
