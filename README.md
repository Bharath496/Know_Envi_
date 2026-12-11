---
title: Know Envi Student Intelligence
emoji: 📊
colorFrom: indigo
colorTo: purple
sdk: docker
app_port: 7860
pinned: false
---

# Know Envi 2.0

**Know Envi** is a free, local-first student performance and academic-risk analytics dashboard built with Python and Streamlit.

The project is designed as a portfolio-grade education analytics system that can run without a paid API, cloud database, or proprietary AI service.

> **Project relationship:** This repository preserves the original standalone Know Envi analytics prototype. The actively developed institutional platform is maintained separately in [EDU_ONE](https://github.com/Bharath496/EDU_ONE). The two repositories are intentionally kept separate; changes are not automatically synchronized.

> **Demo-data safety:** Built-in and generated records are synthetic. Do not upload real student, parent, staff, attendance, health, or financial records to a public demo deployment. Use only an institution-controlled environment with approved access and retention controls for real records.

> **Public free demo:** The supported zero-cost public hosting route for this Streamlit app is [Streamlit Community Cloud](https://share.streamlit.io/). It is a public demo, not a secure institutional data service. The Dockerfile is retained for self-hosted or separately entitled Docker hosting; do not assume a Hugging Face Docker Space runs free on a standard personal account.

## Deploy the public demo for free

[Open Streamlit Community Cloud](https://share.streamlit.io/)

1. Sign in with GitHub and authorize Streamlit Community Cloud to access this public repository.
2. Choose **New app**.
3. Select repository `Bharath496/Know_Envi_`, branch `main`, and main file path `streamlit_app.py`.
4. Select **Deploy**. Community Cloud builds the app and assigns a public `streamlit.app` address.

The app uses the repository's `requirements.txt`; no database credential, API key, or payment method is required for this demo. Community Cloud is free, but its shared CPU/RAM limits and availability policies can change. First loads may be slow, and resource limits can throttle an app. See the [official deployment guide](https://docs.streamlit.io/deploy/streamlit-community-cloud) and [resource-limit documentation](https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app).

**Privacy:** This app is not designed or approved for real student records. Use only its built-in synthetic dataset or anonymized sample files. Do not upload names, register numbers, contact details, grades or attendance tied to identifiable students.


## Highlights

- Built-in demo dataset so the app works immediately
- Upload support for CSV, Excel, and SQLite (including `.xls` through `xlrd`)
- Automatic normalization of common student-data column names
- Department and semester filters
- Academic KPI cards
- Monthly performance trends
- Subject-wise performance analysis
- Attendance vs. score visualization
- Student-level drill-down
- Transparent High / Medium / Low risk alerts
- Human-readable reasons for every risk flag
- Downloadable CSV risk reports
- Data-quality checks for missing and duplicate records
- Responsive Streamlit interface
- Docker-ready deployment

## Risk logic

Know Envi deliberately uses an explainable rule-based risk engine rather than pretending a black-box model is automatically better.

Risk is based on two visible signals:

- academic score
- attendance

The dashboard exposes the reason for every alert, making the output suitable for review by teachers, mentors, or administrators.

The alerts are **decision support**, not an automatic academic judgment.

## Supported inputs

The app accepts:

- `.csv`
- `.xlsx` / `.xls`
- `.db` / `.sqlite` / `.sqlite3`

If an uploaded dataset uses common alternatives such as `name`, `marks`, `attendance`, `dept`, or `sem`, the app attempts to standardize them automatically.

## Run locally

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\activate
```

Linux / macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the dashboard:

```bash
streamlit run streamlit_app.py
```

## Free deployment

The included Dockerfile runs Streamlit on port `7860` for compatible Docker hosts. For the supported zero-cost public demo, use Streamlit Community Cloud as described above. Hugging Face Docker Spaces and other compute-based Docker hosts may require a paid subscription or compute allocation.

No paid database or paid LLM API is required; the built-in dataset is synthetic and all calculations run in the app.

## Repository structure

```text
Know_Envi_/
├── streamlit_app.py
├── src/
│   └── student_dashboard_analysis.py
├── scripts/
│   └── generate_student_dataset.py
├── dashboard_template.md
├── requirements.txt
├── Dockerfile
└── LICENSE
```

The legacy analysis and synthetic-data utilities are retained for experimentation, while the main app is now self-contained and can run immediately with its own demo data.

## Tech stack

- Python
- Streamlit
- Pandas
- NumPy
- Matplotlib
- SQLite / CSV / Excel support
- Docker

## Portfolio summary

> Built a local-first student intelligence dashboard with academic KPIs, attendance-performance analysis, student drill-downs, explainable risk alerts, data-quality checks, file ingestion, and downloadable reports.

## License

MIT
