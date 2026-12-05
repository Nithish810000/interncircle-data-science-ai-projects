# Three evidence-based findings

1. Overall survival was **41.5%**. Female passengers survived at **74.1%**, compared with **21.9%** for male passengers.

2. Survival decreased with class: **63.7%** in First, **50.9%** in Second, and **25.9%** in Third class.

3. Children under 13 survived at **57.4%**. Passengers travelling alone survived at **34.1%**, versus **51.2%** for passengers with family. These are associations, not causal claims.

## Data-quality decisions

- Age: median imputation within sex and passenger class, which preserves plausible group differences.
- Embarkation: mode imputation for two missing records.
- Deck: explicit `Unknown` category rather than discarding mostly-missing records.
- Duplicates: exact duplicates removed only after the audit.

Source: public Titanic dataset from the seaborn-data repository.
