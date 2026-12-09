# Consumer Complaint Analysis

Practice project on **synthetic data**, built with AI assistance. No employer or customer data.

## Business question
Where are complaints and slow responses concentrated?

## Tools
Python, SQL (SQLite), pandas, Matplotlib

## Run
```bash
pip install -r requirements.txt
python analysis.py
```

## Results (15,000 synthetic complaints)
- Credit cards have the most complaints (5,772).
- 64.7% of mortgage complaints take more than 10 days.
- Web is the main channel (9,067).

## Daily workflow
1. Pick one question or improvement.
2. Write or change the code, with comments.
3. Run it and check the numbers.
4. Commit with a short, clear message.
5. Add a line to the development log.

## Development log
- 2026-12-08: First version: data generator, SQL analysis, chart and documentation.

## Next steps
- Add response-time targets by product.
- Build a Tableau dashboard.

## Limitations
The findings reflect assumptions in the data generator, not real complaints.
