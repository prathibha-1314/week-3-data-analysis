# Week 3 – Python & Data Wrangling

This project completes the Week 3 assignment: clean a messy dataset in Pandas, handle missing values, filter rows, and create new columns. It also demonstrates Python data structures, reusable functions, CSV reading, filtering, merging, and Matplotlib/Seaborn visualizations.

## Dataset
The supplied `data.csv` contains 32 rows and 5 columns: Duration, Date, Pulse, Maxpulse, Calories.

Initial checks found 1 missing Date, 2 missing Calories values, and 1 exact duplicate row.

## Cleaning decisions
- Strip surrounding quotes from date values before parsing.
- Parse dates with `errors='coerce'` and forward-fill the missing date from the preceding record.
- Impute missing Calories with the median.
- Remove exact duplicate rows.
- Do not fabricate Pulse, Maxpulse, or Duration values.

## Derived columns
- `Pulse_Range`: Maxpulse minus Pulse.
- `Duration_Category`: Short (up to 30 min), Medium (31–60 min), Long (over 60 min).
- `Calories_Per_Minute`: Calories divided by Duration.

## Filtering
The project includes a filtered dataset containing workouts with Duration >= 45 minutes. This is a demonstration filter, not a judgement of workout quality.

## Visualizations
The notebook creates a Matplotlib calories histogram, a Seaborn duration-versus-calories scatterplot, and a correlation heatmap.

## Project structure
- `data/data.csv`: original supplied data
- `data/cleaned_data.csv`: cleaned dataset with derived columns
- `notebooks/week3_data_wrangling.ipynb`: step-by-step notebook
- `src/data_wrangling.py`: reusable Python script
- `outputs/`: filtered data, summary tables, statistics and charts

## Run locally
```bash
pip install -r requirements.txt
python src/data_wrangling.py
```
Open the notebook in Jupyter and run all cells from top to bottom.

## Libraries
Python, Pandas, NumPy, Matplotlib and Seaborn.
