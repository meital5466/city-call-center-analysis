# City Call Center Analysis

An analysis of one year of calls to a municipal call center (מוקד עירוני), built with Python, Pandas and Matplotlib.

The goal: answer the questions a call-center manager actually asks: **When are we busiest? What do residents call about? Where are we slow?** And then turn the answers into staffing recommendations.

> **About the data:** Raw call-level data from Israeli municipal call centers is not publicly available (only yearly summaries are published). This project uses a **simulated dataset** of ~24,000 calls in 2025, built to look like real call-center data. The analysis methods are the same ones you would use on real data.

---

## Key Findings

### 1. The Center neighborhood generates the most calls
About **25%** of all calls come from the Center. The Industrial zone has the fewest (about 5%) because very few people live there.

![Calls by neighborhood](calls_by_neighborhood.png)

### 2. Sanitation is the #1 reason residents call
Sanitation calls are more than double any other category.

![Calls by category](calls_by_category.png)

### 3. Sunday is the busiest day, Saturday the quietest
Sunday gets about **3 times** more calls than Saturday.
**Recommendation:** put more call-center staff on Sunday shifts.

![Calls by day of week](calls_by_day.png)

### 4. Total calls stay steady all year
Every month gets about 2,000 calls. February looks lower only because it has 28 days, not because it was quieter.

![Calls by month](calls_by_month.png)

### 5. Water calls double in winter ❄️
Water calls in December and January are more than **double** the summer months, because rain brings burst pipes and flooding.
**Recommendation:** add extra staff to the water team in winter.

![Water calls by month](water_by_month.png)

### 6. Noise complaints peak in summer ☀️
Noise complaints in June–August are about **twice** the winter level: open windows, outdoor events, late nights.
**Recommendation:** more noise inspectors on summer evenings.

![Noise calls by month](noise_by_month.png)

### 7. Trees & gardens take the longest to handle
A tree call takes about **74 hours** on average, while a noise complaint takes about **2 hours**. Some of this is natural (pruning needs a truck and scheduling), so each category should be measured against **its own time target (SLA)**, not against other categories.

![Average handling time by category](handling_time.png)

### 8. Calls in the Industrial zone are handled about 40% slower
Average handling time there is about **26 hours**, compared to about **18 hours** in every other neighborhood. I checked that this is **not** because the Industrial zone gets more slow types of calls: its mix of call types is the same as everywhere else, so the delay is real.
**Next step:** meet with the operations manager to find the cause (distance from the crews' base? no dedicated team? lower priority?).

![Average handling time by neighborhood](handling_by_neighborhood.png)

---

## What I Practiced

| Skill | Pandas / Matplotlib |
|---|---|
| Loading data | `read_csv` |
| Counting values | `value_counts` |
| Working with dates | `to_datetime`, `dt.day_name()`, `dt.month` |
| Filtering rows | `df[df["category"] == "Water"]` |
| Group averages | `groupby(...).mean()` |
| Sorting and ordering | `sort_values`, `sort_index`, `reindex` |
| Charts | `plot(kind="bar")`, `plot(kind="barh")`, `savefig` |

---

## Project Files

| File | What it does |
|---|---|
| `city_calls_2025.csv` | The dataset (simulated) |
| `explore.py` | First look at the data and basic counts |
| `charts.py` | Calls by category / neighborhood (change one word to switch) |
| `days.py` | Calls by day of week |
| `months.py` | Calls by month |
| `seasons.py` | Calls of one category by month (Water / Noise) |
| `handling.py` | Average handling time by category / neighborhood |

### Columns in the dataset

| Column | Meaning |
|---|---|
| `call_id` | Call number |
| `date`, `time` | When the call came in |
| `category` | What the call is about |
| `neighborhood` | Where the problem is |
| `handling_hours` | Hours until the call was handled |
| `status` | `Closed` or `Open` |

---

## How to Run

```bash
pip install -r requirements.txt
python explore.py
```

Then run any of the other scripts the same way.

---

## About Me

I'm **Meital**. I manage a municipal security operations center (חמ"ל) and build management systems for businesses and local councils. I have a background in criminology and law enforcement. I'm currently studying Python, Data Analysis and AI. This project comes from questions I deal with in my real work.
