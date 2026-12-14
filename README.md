# ResearchKit — Free Python Research Data Analysis Demo
A beginner-friendly Jupyter notebook showing university students how to inspect a CSV, summarize real open data, and create a publication-style scientific figure with Python.

**[Open the free tutorial](https://nabinpandey16.github.io/researchkit-data-analysis-demo/)** · **[Download the demo ZIP](docs/assets/ResearchKit_Free_Demo_v1.0.zip)** · [Preview the notebook](notebooks/00_free_demo.ipynb)

![Example scatter plot of iris petal length by species](outputs/demo_petals.png)

## Start in 20 minutes
1. Download and extract the free demo ZIP.
2. Install Python 3.12 and open a terminal in the extracted folder.
3. Run `python -m venv .venv`, activate the virtual environment, then `python -m pip install -r requirements.txt`.
4. Run `python -m jupyterlab`, open `notebooks/00_free_demo.ipynb`, select Python 3 and run all cells.
5. Locate exported figures and tables in `outputs/`.

For detailed Windows/macOS/Linux instructions, see the README inside the demo ZIP or the [quick-start PDF](QUICK_START.pdf).

## What you will learn
- Inspect and audit a tabular CSV with pandas.
- Calculate sample counts, means, medians and standard deviations.
- Plot individual observations with Matplotlib, label measurements and export PNG/PDF.
- Write cautious interpretations without implying causality or universal generalization.

## Reproduce and verify
`python tests/run_notebooks.py` executes all standard Python code cells directly. Tested with Python 3.12.16; see [test report](test-docs/TEST_REPORT.txt). JupyterLab frontend and platform-specific installation have not been independently tested.

## Data and license
Fisher, R. A. (1936). Iris [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C56C76. CC BY 4.0. See [data provenance](data/PROVENANCE.md) and the [demo redistribution terms](LICENSE.txt). The notebook and documentation were created with AI assistance and executed during preparation.

The repository contains only educational free-demo materials. It is not a checkout or paid product distribution site.

## Feedback
Use [GitHub Issues](https://github.com/nabinpandey16/researchkit-data-analysis-demo/issues) to report setup errors or suggest improvements. Please do not post private datasets or personal information.
