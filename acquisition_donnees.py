"""Reproduit l'acquisition officielle UCI. Aucun scraping de page HTML.

Usage : python acquisition_donnees.py
Si le XLS est déjà fourni, aucun accès internet n'est nécessaire.
"""
from pathlib import Path
from io import BytesIO
from urllib.request import urlopen
from zipfile import ZipFile
import hashlib
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'
DATA.mkdir(exist_ok=True)
SOURCE = 'https://archive.ics.uci.edu/static/public/350/default+of+credit+card+clients.zip'
EXPECTED = '30c6be3abd8dcfd3e6096c828bad8c2f011238620f5369220bd60cfc82700933'
XLS = DATA / 'default of credit card clients.xls'
CSV = DATA / 'credit_clients.csv'
EXPECTED_CSV = 'debf24d75b240e4f9e7faecd964ae5859976878bb9a19917962ed5670992c83b'

def main():
    if XLS.exists():
        content = XLS.read_bytes()
    else:
        with urlopen(SOURCE, timeout=60) as response:
            archive = response.read()
        with ZipFile(BytesIO(archive)) as z:
            candidates = [n for n in z.namelist() if Path(n).name.lower() == XLS.name.lower()]
            if len(candidates) != 1:
                raise ValueError('Fichier XLS UCI introuvable ou ambigu.')
            content = z.read(candidates[0])
    if hashlib.sha256(content).hexdigest() != EXPECTED:
        raise ValueError('Empreinte XLS différente de celle de la version étudiée.')
    # Le CSV fourni est vérifié sans nécessiter xlrd ; la conversion requiert xlrd.
    if CSV.exists():
        normalized = CSV.read_bytes().replace(b'\r\n', b'\n')
        if hashlib.sha256(normalized).hexdigest() != EXPECTED_CSV:
            raise ValueError('Empreinte CSV différente de la version étudiée.')
        if not XLS.exists(): XLS.write_bytes(content)
        print('XLS et CSV fournis : empreintes vérifiées.')
        return
    frame = pd.read_excel(BytesIO(content), header=1).rename(columns={'default payment next month':'DEFAULT'})
    if frame.shape != (30000,25) or not frame.ID.is_unique or set(frame.DEFAULT.unique()) != {0,1}:
        raise ValueError('Structure inattendue des données.')
    if not XLS.exists(): XLS.write_bytes(content)
    frame.to_csv(CSV,index=False,lineterminator='\n')
    print('Acquisition UCI et intégrité des données : OK.')

if __name__ == '__main__':
    main()
