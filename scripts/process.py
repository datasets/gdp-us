import csv
from io import StringIO

import requests

# BEA NIPA flat files (keyless, updated with every GDP release).
# Series codes are listed in SeriesRegister.txt in the same folder.
BASE = 'https://apps.bea.gov/national/Release/TXT/'
HEADERS = {'User-Agent': 'datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)'}

# Output column -> (BEA series code, divisor to get billions)
SERIES = {
    'level-current': ('A191RC', 1000),   # GDP, current dollars, millions
    'level-chained': ('A191RX', 1000),   # Real GDP, chained (2017) dollars, millions
    'change-current': ('A191RP', 1),     # GDP, current dollars, percent change, annual rate
    'change-chained': ('A191RL', 1),     # Real GDP, percent change, annual rate
}


def process():
    headers = ['date'] + list(SERIES)
    year = extract('NipaDataA.txt', lambda p: p)
    quarter = extract('NipaDataQ.txt', fix_quarter)
    writedata('year', headers, year)
    writedata('quarter', headers, quarter)


def fix_quarter(period):
    # 1947Q1 -> 1947-01-01
    year, q = period.split('Q')
    return f'{year}-{(int(q) - 1) * 3 + 1:02d}-01'


def extract(filename, fix_date):
    response = requests.get(BASE + filename, headers=HEADERS, timeout=120)
    response.raise_for_status()
    wanted = {code: (col, div) for col, (code, div) in SERIES.items()}
    rows = {}
    for code, period, value in csv.reader(StringIO(response.text)):
        if code not in wanted:
            continue
        col, div = wanted[code]
        value = float(value.replace(',', '')) / div
        value = round(value, 1)
        rows.setdefault(period, {})[col] = int(value) if value.is_integer() else value
    data = []
    for period in sorted(rows):
        row = rows[period]
        # Keep periods that have levels; changes are blank for the first period
        if 'level-current' not in row or 'level-chained' not in row:
            continue
        data.append([fix_date(period)] + [row.get(col, '') for col in SERIES])
    return data


def writedata(name, headers, data):
    with open(f'data/{name}.csv', 'w', newline='') as fo:
        writer = csv.writer(fo, lineterminator='\n')
        writer.writerow(headers)
        writer.writerows(data)


if __name__ == '__main__':
    process()
