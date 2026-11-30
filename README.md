# BEL FinPulse Dashboard

A separate Streamlit financial dashboard project for Bharat Electronics Limited (BEL).

## Files
- `app.py`: complete Streamlit dashboard
- `BEL_Master_Data.xlsx`: normalized historical financial data, source register, methodology, and preserved raw Screener tabs
- `requirements.txt`: Python dependencies
- `.streamlit/config.toml`: dark theme configuration

## Run locally (optional)
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Create a new public GitHub repository, e.g. `BEL-FinPulse-Dashboard`.
2. Upload all files and folders from this project ZIP (including `.streamlit`).
3. Open https://share.streamlit.io/ and sign in with GitHub.
4. Click **Create app**.
5. Select your repository, branch `main`, and main file path `app.py`.
6. Click **Deploy**.

## Data and limitations
- Historical data comes from the user-provided Screener consolidated Excel export.
- Amounts are in ₹ crore as shown in the export.
- EBIT/EBITDA and selected ratios are derived; definitions are listed in the workbook.
- Beneish M-Score is intentionally not calculated because the supplied export does not provide all required component inputs on a sufficiently clear and consistent basis.
- Verify at least two years against BEL annual reports and update Source Register with exact page references before submission.
- Forecast page is a scenario sensitivity tool, not management guidance.
- This is an academic project, not investment advice.
