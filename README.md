<a className="gh-badge" href="https://datahub.io/core/gdp-us"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

In 1946, the first full year of peace, the US economy shrank by 12%, more than four times the fall of 2009. US gross domestic product (GDP) every year since 1929 and every quarter since 1947, in current dollars and in chained 2017 dollars (which strip out inflation), with growth rates, from the US Bureau of Economic Analysis (BEA).

## Data

Source: BEA's NIPA flat files (`NipaDataA.txt`, `NipaDataQ.txt` at
https://apps.bea.gov/national/Release/TXT/), series A191RC (GDP, current
dollars), A191RX (real GDP, chained 2017 dollars), A191RP and A191RL (percent
change from the preceding period, current and chained dollars; quarterly
changes are at seasonally adjusted annual rates). Levels are in billions of
dollars. Each change is for the period on its row; the first period has no
change. (Before November 2026 the change columns were shifted one period
early.)

The calculation of GDP and, in particular, chained measures of GDP involves
some complexities. You can read more about the benefits and issues of BEA's
Chain Indexes in the [BEA's 1997 Survey of Current Business][bea-1997].

[bea-1997]: http://www2.econ.iastate.edu/classes/econ302/vandewetering/BEA.html

## Preparation

Requires Python. Install the requirements:

    pip install -r scripts/requirements.txt

Then run the script to get the data:

    python scripts/process.py

## Automation
Up-to-date (auto-updates every month) gdp-us dataset could be found on the datahub.io: https://datahub.io/core/gdp-us

## License

Public Domain Dedication and License.

Note we assume source data is public domain as US Federal Government.

