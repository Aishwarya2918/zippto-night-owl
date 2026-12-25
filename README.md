# Zippto Night Owl: should night delivery continue?

**Answer:** not in its current form. Night loses Rs 21.52 per order; free delivery lowers margin and its lift fades to zero by week 8.

- Report and CFO memo: [outputs/report.pdf](outputs/report.pdf)
- Answer table with queries: [outputs/answers.md](outputs/answers.md)
- Live dashboard: https://zippto-night-owl-curenyfhdrwjpv2jrufmdu.streamlit.app/

## Reproduce
1. `pip install -r requirements.txt`
2. Unzip the contest dataset into `data/raw/`
3. `python run.py && python analysis.py && python report.py && python crosscheck.py`
4. `streamlit run app.py`

`sql/` cleaning and 12 questions · `analysis.py` economics, experiment, forecast · `app.py` dashboard
