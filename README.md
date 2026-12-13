# MA719_FINAL_PROYECT
# Penguin Body Mass Analysis: Males vs Females

This is my individual data analysis project for **MA719-7-AU/AT Programming for Data Scientists**. It investigates whether male penguins weigh more than female penguins, both across the entire dataset and within each species.

## Repository Contents

- `analysis.ipynb`: The main Jupyter notebook containing data loading, exploratory checks, data cleaning, statistical summaries, custom function usage, and a grouped bar chart.
- `helpers.py`: Custom Python module containing two documented helper functions (`calculate_difference` and `classify_weight`).
- `test_helpers.py`: Unit tests written with `pytest` verifying the helper functions, including boundary conditions.
- `penguins.csv`: The Penguins dataset supplied in the MA719 module materials.
- `body_mass_by_sex_and_species.png`: Saved visualization comparing average body mass across species and sex.

## Research Question

Do male penguins weigh more than female penguins, and by how much (both overall and within each species)?

## Main Finding

Yes: across the 133 penguins with complete sex and weight records, males weigh an average of **4,513.2 g** compared to **3,830.9 g** for females—a difference of **682.3 g**. This pattern holds consistently within every species (Adelie: +624.0 g, Chinstrap: +542.2 g, Gentoo: +740.3 g).
