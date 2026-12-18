# MLE Wastewater Modelling Tool

Streamlit translation of `Simple Wastewater Modelling Tool.xlsx`, worksheet `MLE Model`.

## Run locally

1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Run `pip install -r requirements.txt`.
4. Run `streamlit run app.py`.

## Publish on Streamlit Community Cloud

1. Create a GitHub repository and upload `app.py`, `model.py`, and `requirements.txt`.
2. In Streamlit Community Cloud choose **Create app**, select the repository and `app.py`, and deploy.

## Engineering notes

- Original worksheet cell references are preserved in `model.py` and the interface.
- The app computes results on every input change; no Excel runtime is needed.
- Input controls are the original blue input cells, plus the worksheet's volume/MLSS selection.
- Values in the original worksheet are retained as defaults.
- Formula translation follows the original calculations, including unusual assumptions or potential issues. It is not a technical endorsement.
- Check unusual conditions (zero flow, extreme SRT, negative concentrations) and verify outputs against Excel before engineering use.
