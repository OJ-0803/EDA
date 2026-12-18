# Olympic Data Analysis

An interactive Exploratory Data Analysis (EDA) project exploring 120 years of Olympic history (1896–2016), built using Python and Streamlit.

**Live Application:** https://olympicdatasetill2016.streamlit.app/

## Project Overview

This project explores historical Olympic data to identify patterns and trends across athletes, countries, sports and medal performances. It uses data analysis and visualization techniques to present insights through an interactive dashboard.

## Features

- **Medal Tally:** Explore medal counts by country, year and medal category.
- **Overall Analysis:** Examine Olympic participation, events, sports and athlete statistics over time.
- **Country-Wise Analysis:** Analyse the Olympic performance of individual countries.
- **Athlete-Wise Analysis:** Explore athlete-level statistics and participation patterns.

## Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Plotly
- Streamlit
- SciPy
- Google Drive for dataset hosting

## Project Structure

```text
EDA/
│
├── app.py
├── helper.py
├── preprocessor.py
├── index.ipynb
├── requirements.txt
└── README.md
```

## Dataset

The dataset was obtained from Kaggle:

[120 Years of Olympic History – Athletes and Results](https://www.kaggle.com/datasets/mysarahmadbhat/120-years-of-olympic-history-athletes-and-results)

The project uses the following files:

- `athlete_events.csv`
- `noc_regions.csv`

The datasets are hosted on Google Drive and downloaded by the application when it starts. They are not stored in this GitHub repository.

## Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/OJ-0803/EDA.git
cd EDA
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Run the Streamlit application**

```bash
streamlit run app.py
```

## Deployment

The application is deployed using Streamlit Community Cloud and connected directly to this GitHub repository.

[View Live Application](https://olympicdatasetill2016.streamlit.app/)

## Author

**Soham Jha**

GitHub: [OJ-0803](https://github.com/OJ-0803)

---

If you find this project useful, feel free to explore the repository and the live application.
