# Machine learning et risque de crédit

**Master MECEN – Université de Tours | Machine Learning & Web Scraping**  
Version approfondie, décembre 2026.

## Problématique

**En quoi le machine learning répond-il au problème des défauts de crédit ?**

Ce projet étudie la prédiction du défaut de paiement le mois suivant chez 30 000 détenteurs de carte de crédit à Taïwan. Il compare des références simples, un logit régularisé, une forêt aléatoire et un gradient boosting. L'objectif est de mesurer la valeur prédictive et d'interpréter le compromis entre défauts détectés et fausses alertes.

## Livrables

- [`02_projet_final_credit.ipynb`](02_projet_final_credit.ipynb) : notebook final exécuté, avec code, tableaux, 18 figures et interprétations économiques.
- `02_projet_final_credit.html` : lecture du notebook sans exécuter le code (export autonome, sans cellules de code en entrée).
- [`resultats_finaux/`](resultats_finaux/) : figures, résultats CSV et synthèse JSON.
- [`acquisition_donnees.py`](acquisition_donnees.py) : vérification des empreintes des fichiers fournis et reconstruction du CSV si absent à partir du XLS officiel.
- [`executer_notebook.py`](executer_notebook.py) : réexécution et sauvegarde des sorties du notebook.
- `data/` et `partitions.csv` : données originales et partition historique.
- `01_premier_avancement.ipynb`, `analyse_credit.py`, `Premier_point_avancement.*` et résultats à la racine : **version historique de novembre**, conservée pour la traçabilité. Les résultats définitifs de cette version approfondie se trouvent dans `resultats_finaux/`.
- [`PROMPTS_ET_IA.md`](PROMPTS_ET_IA.md) : assistance IA, demandes et hypothèses de modélisation.

## Principaux résultats

Sur validation (6 001 observations), le gradient boosting obtient une AP de 0,560 et une AUC de 0,780. Il est sélectionné selon l'AP moyenne de validation croisée (0,562), avant l'évaluation finale.

| Modèle / référence | AP sur test | AUC-ROC sur test |
| --- | ---: | ---: |
| Référence constante | 0,221 | 0,500 |
| Règle PAY_0 ≥ 2 | 0,384 | 0,649 |
| Logit calibré | 0,529 | 0,765 |
| Gradient boosting calibré | 0,553 | 0,778 |

Le test comprend 6 000 clients dont 1 327 en défaut. Le seuil 0,16 a été fixé en validation selon un coût hypothétique `5 × FN + FP`. Le gradient boosting détecte 994 défauts (74,9 %), en manque 333, produit 1 743 fausses alertes. Avec un seuil de 0,5, il détecte seulement 505 défauts, mais produit moins de fausses alertes (258). À coûts hypothétiques constants, la politique principale réduit le coût de 25,6 % par rapport à la règle métier, et 5,1 % par rapport au logit réglé sur le même scénario. Ces unités ne sont ni des euros ni des pertes effectivement évitées.

![Comparaison des politiques](resultats_finaux/13_cout_test.png)

Le résultat illustre l'intérêt du machine learning pour hiérarchiser les risques et cibler le suivi. Il ne prouve pas l'efficacité d'une intervention préventive. La base date de 2005, concerne une population déjà financée et n'inclut ni revenus ni pertes observées. Aucune généralisation directe à une banque française n'est revendiquée.

## Reproduire dans VS Code (Windows)

Ouvrir la racine du dossier, contenant ce README et les données. Python 3.13.5 a été utilisé pour l'exécution ; un environnement Python 3.12 ou 3.13 est conseillé. Dans le terminal PowerShell :

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe acquisition_donnees.py
.\.venv\Scripts\python.exe executer_notebook.py
```

Ou, avec les extensions Python et Jupyter de VS Code, ouvrir `02_projet_final_credit.ipynb`, sélectionner l'interpréteur `.venv` comme noyau et cliquer sur **Run All**. Le notebook est déjà exécuté : il peut être consulté sans relancer les calculs. Pour un nouvel export HTML sans code d'entrée :

```powershell
.\.venv\Scripts\python.exe -m jupyter nbconvert --to html --no-input 02_projet_final_credit.ipynb
```

Les données et partitions sont fournies ; l'exécution du notebook ne nécessite pas d'accès internet. Le script d'acquisition télécharge le XLS seulement si absent. La conversion nécessite `xlrd`. Le téléchargement n'est pas un scraping HTML.

## Protocole

- Apprentissage 17 999, validation 6 001, test 6 000 ; profils identiques regroupés.
- EDA approfondie limitée à l'apprentissage ; le premier jet avait exploré les statistiques globales.
- Prétraitement dans les pipelines et ajout de huit variables synthétiques.
- Grille de 12 configurations sur trois plis groupés stratifiés, AP comme critère de sélection.
- Calibration sigmoïde hors pli sur apprentissage. Seuils choisis en validation, modèles figés avant test.
- Bootstrap apparié par groupes, importance par permutation, comparaison avec/sans variables démographiques et diagnostic des erreurs.

## Sources et attribution

- Yeh, I. (2009). *Default of Credit Card Clients* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C55S3H — CC BY 4.0. CSV dérivé du XLS officiel, identique au premier avancement.
- Yeh, I.-C. & Lien, C.-H. (2009). *The comparisons of data mining techniques for the predictive accuracy of probability of default of credit card clients*. https://doi.org/10.1016/j.eswa.2007.12.020
- Lessmann et al. (2015). *Benchmarking state-of-the-art classification algorithms for credit scoring: An update of research*. https://www.sciencedirect.com/science/article/pii/S0377221715004208
- *Advancing credit risk modelling with Machine Learning: A comprehensive review of the state-of-the-art* (2024). https://doi.org/10.1016/j.engappai.2024.109082
- Ayari, Guetari & Kraïem (2025, vol. 2026). *Machine learning powered financial credit scoring: a systematic literature review*. https://doi.org/10.1007/s10462-025-11416-2

Assistance IA documentée dans `PROMPTS_ET_IA.md`. Les calculs ont été exécutés ; les choix scientifiques restent à relire et défendre par les auteurs. Le projet est un exercice pédagogique, non un outil de décision bancaire.
