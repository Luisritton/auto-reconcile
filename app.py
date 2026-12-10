"""Streamlit dashboard for auto-reconcile, in English and Portuguese: pick files, tune parameters, view results."""

import io
import sys
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

# Lets this file import the reconcile package from the src folder.
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from app_text import TEXT  # noqa: E402
from reconcile.pipeline import run_pipeline  # noqa: E402

SAMPLE_DIR = Path(__file__).resolve().parent / "data" / "sample"
SAMPLE_BANK = SAMPLE_DIR / "bank_transactions.csv"
SAMPLE_INVOICES = SAMPLE_DIR / "invoices.csv"

# Runs the pipeline on the file contents; cached, so the same inputs do not run again.
@st.cache_data
def run_cached(bank_bytes, bank_name, invoices_bytes, invoices_name,
               date_window_days, min_similarity, fuzzy_date_window_days):
    bank_file = io.BytesIO(bank_bytes)
    bank_file.name = bank_name
    invoices_file = io.BytesIO(invoices_bytes)
    invoices_file.name = invoices_name
    return run_pipeline(
        bank_file, invoices_file, date_window_days, min_similarity, fuzzy_date_window_days
    )


# Formats a number as Brazilian currency with two decimals, for example R$ 40.807,35.
def format_brl(value):
    text = f"{value:,.2f}"
    return "R$ " + text.replace(",", "X").replace(".", ",").replace("X", ".")


# Shows one table on screen, and a CSV download button that always saves the original values.
def show_table(df, file_name, download_label, display_df=None):
    st.dataframe(df if display_df is None else display_df)
    st.download_button(
        download_label,
        data=df.to_csv(index=False).encode("utf-8-sig"),
        file_name=file_name,
        mime="text/csv",
    )


# Draws the whole page: explanation, data source, parameters, metrics, chart and result tables.
def main():
    st.set_page_config(page_title="Auto-Reconcile", layout="wide")
    language = st.sidebar.radio("Language / Idioma", list(TEXT), horizontal=True, key="language")
    t = TEXT[language]

    st.title(t["title"])
    st.caption(t["caption"])
    with st.expander(t["how_title"], expanded=False):
        st.markdown(t["how"])

    st.sidebar.header(t["data"])
    source = st.sidebar.radio(t["source"], ["sample", "upload"], format_func=t.get, key="source")

    if source == "upload":
        bank_upload = st.sidebar.file_uploader(t["bank_file"], type="csv", key="bank_file")
        invoices_upload = st.sidebar.file_uploader(t["invoice_file"], type="csv", key="invoice_file")
        if bank_upload is None or invoices_upload is None:
            st.info(t["need_files"])
            st.stop()
        bank_bytes, bank_name = bank_upload.getvalue(), bank_upload.name
        invoices_bytes, invoices_name = invoices_upload.getvalue(), invoices_upload.name
    else:
        bank_bytes, bank_name = SAMPLE_BANK.read_bytes(), SAMPLE_BANK.name
        invoices_bytes, invoices_name = SAMPLE_INVOICES.read_bytes(), SAMPLE_INVOICES.name

    st.sidebar.header(t["parameters"])
    date_window_days = st.sidebar.slider(t["exact_window"], 0, 7, 2, key="exact_window")
    min_similarity = st.sidebar.slider(t["similarity"], 0.0, 1.0, 0.6, step=0.05, key="similarity")
    fuzzy_date_window_days = st.sidebar.slider(
        t["fuzzy_window"], 0, 60, 30, help=t["fuzzy_help"], key="fuzzy_window",
    )

    try:
        result = run_cached(
            bank_bytes, bank_name, invoices_bytes, invoices_name,
            date_window_days, min_similarity, fuzzy_date_window_days,
        )
    except ValueError as error:
        st.error(t["error"].format(error=error))
        st.stop()

    summary = result["summary"]
    metrics = st.columns(4)
    metrics[0].metric(t["rate"], f"{summary['reconciled_rate'] * 100:.1f}%")
    metrics[1].metric(t["count"], summary["reconciled_count"])
    metrics[2].metric(t["pending_bank_amount"], format_brl(summary["pending_bank_amount"]))
    metrics[3].metric(t["pending_invoice_amount"], format_brl(summary["pending_invoice_amount"]))

    st.subheader(t["chart_title"])
    stages = [t["exact"], t["fuzzy"], t["unmatched"]]
    counts = [summary["exact_count"], summary["fuzzy_count"], len(result["pending_bank"])]
    chart_data = pd.DataFrame({t["type"]: stages, t["transactions"]: counts})
    bars = alt.Chart(chart_data).encode(
        # The axis always starts at zero, so the bar lengths are comparable.
        x=alt.X(t["transactions"], scale=alt.Scale(domainMin=0)),
        y=alt.Y(t["type"], sort=stages, title=None),
    )
    st.altair_chart(
        bars.mark_bar(size=28) + bars.mark_text(align="left", dx=6, color="gray").encode(text=t["transactions"]),
        height=180,
    )

    reconciled_view = (
        result["reconciled"]
        .drop(columns=["match_score"])
        .assign(match_stage=lambda df: df["match_stage"].map(t))
    )

    tab1, tab2, tab3 = st.tabs(t["tabs"])
    with tab1:
        show_table(result["reconciled"], "reconciled.csv", t["download"], reconciled_view)
    with tab2:
        show_table(result["pending_bank"], "pending_bank.csv", t["download"])
    with tab3:
        show_table(result["pending_invoices"], "pending_invoices.csv", t["download"])


main()
