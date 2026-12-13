"""Exécuter le notebook final de bout en bout et enregistrer ses sorties."""
from pathlib import Path
import nbformat
from nbclient import NotebookClient

ROOT=Path(__file__).resolve().parent
PATH=ROOT/'02_projet_final_credit.ipynb'

def main():
    nb=nbformat.read(PATH,as_version=4)
    client=NotebookClient(nb,timeout=600,kernel_name='python3',resources={'metadata':{'path':str(ROOT)}})
    client.execute()
    nbformat.write(nb,PATH)
    print('Notebook exécuté et enregistré :',PATH)

if __name__=='__main__':
    main()
