# A historical Netflix catalogue

Exploratory analysis by Armel Stéphane Novak KI. The refactored notebook compares formats, recorded addition dates, country fields and movie durations. It uses the public Kaggle snapshot published by Shivam Bansal. The last recorded addition is 25 September 2021.

## Reproduce the analysis

```bash
git clone https://github.com/ArmelKI/Netflix_data_Analysis_V2.git
cd Netflix_data_Analysis_V2
git switch codex/catalogue-reproductible
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter lab notebooks/netflix_analysis.ipynb
```

The country comparison also runs with the Python standard library alone.

```bash
python catalogue.py --output catalogue.json
python -m unittest -v
```

## Count co-productions

A title listing France and Belgium adds one mention to each country, or contributes half a credit to each when one title has a total weight of one. Blank country fields are reported separately. Country labels come from the source metadata. These counts describe the file and do not measure audiences, production budgets, business strategy or today's catalogue. The timeline uses addition dates rather than release dates and 2021 is a partial year.

Source [Netflix Movies and TV Shows, Shivam Bansal](https://www.kaggle.com/datasets/shivamb/netflix-shows) (version 5, CC0).
