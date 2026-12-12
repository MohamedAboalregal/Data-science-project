from pathlib import Path
import json
import pandas as pd
import requests

ROOT = Path(__file__).resolve().parent
RAW = ROOT / 'data' / 'raw'
OUT = ROOT / 'data' / 'processed' / 'world_bank_ppp_by_country.csv'
INDICATORS = {
    'gdp_per_capita_ppp': 'NY.GDP.PCAP.PP.CD',
    'ppp_conversion_factor': 'PA.NUS.PPP',
    'fx_local_per_usd': 'PA.NUS.FCRF',
}
frames = []
for key, indicator in INDICATORS.items():
    response_path = RAW / f'{key}_response.json'
    if not response_path.exists():
        response = requests.get(
            f'https://api.worldbank.org/v2/country/all/indicator/{indicator}',
            params={'format': 'json', 'per_page': 20000, 'mrnev': 1},
            timeout=45,
        )
        response.raise_for_status()
        payload = response.json()
        if not isinstance(payload, list) or len(payload) < 2 or payload[1] is None:
            raise RuntimeError(f'World Bank returned no rows for {indicator}: {payload!r}')
        response_path.write_bytes(response.content)
    else:
        payload = json.loads(response_path.read_text(encoding='utf-8'))
    rows = []
    for item in payload[1] or []:
        code = item.get('country', {}).get('id')
        value = item.get('value')
        if code and value is not None:
            rows.append({
                'country_code': code,
                f'{key}_year': int(item['date']),
                key: float(value),
            })
    frames.append(pd.DataFrame(rows))
combined = frames[0]
for frame in frames[1:]:
    combined = combined.merge(frame, on='country_code', how='outer', validate='one_to_one')
combined.to_csv(OUT, index=False)
print('saved combined', OUT, combined.shape)
for key in INDICATORS:
    year_col = f'{key}_year'
    print(key, 'rows', int(combined[key].notna().sum()), 'years', combined[year_col].value_counts().sort_index().to_dict())
print('CSV missingness', combined.isna().sum().to_dict())
