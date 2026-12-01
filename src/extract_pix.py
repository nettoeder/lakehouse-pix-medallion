"""Extract Pix by municipality from BCB open data API and save the raw JSON."""
import json
import sys
from pathlib import Path

import requests

BASE_URL = (
    "https://olinda.bcb.gov.br/olinda/servico/Pix_DadosAbertos/versao/v1/odata/"
    "TransacoesPixPorMunicipio(DataBase=@DataBase)"
)


def extract(data_base: str, out_dir: Path) -> Path:
    params = {"@DataBase": f"'{data_base}'", "$format": "json"}
    resp = requests.get(BASE_URL, params=params, timeout=180)
    resp.raise_for_status()
    payload = resp.json()
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"pix_municipio_{data_base}.json"
    out.write_text(json.dumps(payload), encoding="utf-8")
    print(f"{len(payload['value'])} rows saved to {out}")
    return out


if __name__ == "__main__":
    extract(sys.argv[1] if len(sys.argv) > 1 else "202501", Path("data"))