# Mental Health Analysis

A Streamlit prototype for visualizing a single set of self-reported lifestyle and stress inputs. It is an educational demonstration, not a diagnostic or clinical tool.

## Approach and features

`pda.py` collects inputs such as sleep, exercise, academic pressure, stress and anxiety; maps levels to numbers; renders plots; and displays simple threshold-based messages. It uses Python, Streamlit, pandas, Matplotlib and Seaborn. No trained ML model is evident in this prototype; `app.py` is empty.

## Setup and use

With Python installed, clone this repository and install the imported packages: `pip install streamlit pandas matplotlib seaborn`. Run `streamlit run pda.py`, then enter sample values in the interface. Setup is based on the source and has not been tested here.

## Limitations and future work

The threshold messages are illustrative; no clinical validation is documented. Possible improvements include tests, clearer input handling and a privacy review before deployment. Repository owner: [charandeep2107](https://github.com/charandeep2107); see commit history for contributions.
