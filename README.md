# Arka Sokaklar Episode Duration Analysis

This project analyzes and visualizes how episode durations of the Turkish TV series **Arka Sokaklar** have evolved across seasons and episodes, using data collected from its YouTube playlist.

## Project Structure

| File | Description |
| --- | --- |
| `ARKA SOKAKLAR BÜTÜN BÖLÜMLER _ FULL HD.xlsx` | Raw dataset exported from the YouTube playlist (`Playlist data` sheet). Contains 17 columns (title, description, views, likes, comments, duration, upload time, video URL, tags, etc.) across 750 episode records. |
| `arka_sokaklar_episode_durations.csv` | Simplified CSV dataset containing episode numbers and durations (`episode_number`, `duration_seconds`, `duration_minutes`, `duration_hhmmss`). |
| `graph.py` | Python analysis script that loads and cleans the Excel data, automatically detects seasons, and generates high-resolution PDF plots. |
| `README.md` | Project documentation. |

## Data Processing Pipeline

When `graph.py` is executed, it performs the following steps:

1. **Load Data:** Reads the `Playlist data` sheet from `ARKA SOKAKLAR BÜTÜN BÖLÜMLER _ FULL HD.xlsx` using `pandas`.
2. **Extract Episode Numbers:** Extracts numeric episode numbers from the `Title` column via regex (`(\d+)`) and sorts episodes in ascending order.
3. **Automatic Season Detection:** Identifies `SEZON FİNALİ` (season finale) markers in episode titles to automatically assign season numbers.
4. **Outlier Filtering:** Filters out abnormally short or erroneous video entries under 50 minutes (e.g., Episode 513 at `26.12 min`).
   - *Note:* To plot only the first 19 seasons, uncomment `# df_clean = df_clean[df_clean["Season"] <= 19]` in `graph.py`.
5. **Season Statistics:** Computes the mean (`mean`) and standard deviation (`std`) of episode durations for each season.

## Generated Plots

Running the script saves two 300 DPI PDF figures to the project directory:

- **`grafik_1_sezon_ortalamalari.pdf`** (*Episode Durations by Season - Average and Std Deviation*): Displays the average episode duration per season with a blue line/markers and standard deviation as red error bars.
- **`grafik_2_bolum_dagilimi.pdf`** (*Arka Sokaklar - Episode Duration Distribution*): Shows a scatter plot of individual episode durations across episode numbers.

## Setup and Usage

### Prerequisites

- Python 3.8+
- `pandas`
- `matplotlib`
- `openpyxl` (required for reading `.xlsx` files)

Install the dependencies:

```bash
pip install pandas matplotlib openpyxl
```

### Run

Execute the script from the project root:

```bash
python graph.py
```

The plots will be displayed interactively and saved as PDF files in the project directory.
