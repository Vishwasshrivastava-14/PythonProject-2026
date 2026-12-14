# PythonProject-2026
This is my python semester project of session of 2026-27 
# 📊 Student Performance Analyzer

**PS No. 88** · B.Tech CSE (AI & ML) in association with Microsoft
**Rungta International Skills University – School of Computer Science and Engineering**

A menu-driven Python console application that reads student marks from a CSV file, calculates **total, percentage and grade** for each student, computes **class statistics**, finds the **topper**, and presents the results with **charts**.

---

## ✨ Features

- Loads student data from a CSV file using **Pandas**
- Calculates **total**, **percentage** and **grade** for every student
- Computes **mean, median and standard deviation** of percentages using **NumPy**
- Displays the **topper** and **subject-wise averages**
- Plots a **bar chart** (student percentages + subject averages) and a **histogram** (percentage distribution) with titles and axis labels
- Saves the charts as PNG files in the `charts/` folder
- **Validates input**: rows with non-numeric or out-of-range marks (outside 0–100) are skipped with a clear message
- Handles a missing or empty CSV file without crashing

## 🛠️ Tech Stack

Python 3 · Pandas · NumPy · Matplotlib

## 🎓 Grading Scheme

Marks are out of 100 in each of Maths, Physics and Chemistry (total 300).

`Percentage = Total / 300 × 100`

| Percentage | Grade |
|------------|-------|
| ≥ 90 | A |
| ≥ 75 | B |
| ≥ 60 | C |
| ≥ 40 | D |
| < 40 | F |

## 📁 Project Structure

```
student-performance-analyzer/
├── student_analyzer.py   # Main program (single .py file)
├── students.csv          # Sample dataset
├── requirements.txt      # Dependencies
├── charts/               # Generated charts (bar_chart.png, histogram.png)
└── README.md
```

## ⚙️ Installation

```bash
git clone https://github.com/<your-username>/student-performance-analyzer.git
cd student-performance-analyzer
pip install -r requirements.txt
```

## ▶️ Usage

```bash
python student_analyzer.py                # uses students.csv
python student_analyzer.py my_data.csv    # or pass your own CSV file
```

Menu:

```
===== Student Performance Analyzer =====
1. Result (Total, Percentage, Grade)
2. Statistics (Mean, Median, Std Dev, Topper, Charts)
3. Exit
Enter your choice:
```

| Option | What it does |
|--------|--------------|
| **1** | Prints total, percentage and grade for each student |
| **2** | Prints mean, median, std dev, topper and subject averages, then displays the charts |
| **3** | Exits the program |

## 📄 Input Format

A CSV file **without a header** (a header row is also accepted and skipped automatically). Each row is: `Name, Maths, Physics, Chemistry`

```csv
Aman,80,70,90
Riya,60,65,70
Karan,40,35,50
```

## 🧪 Test Cases

| # | Scenario | Input | Menu | Expected Output |
|---|----------|-------|------|-----------------|
| 1 | Normal input | `Aman,80,70,90`<br>`Riya,60,65,70`<br>`Karan,40,35,50` | 1 | `Aman \| 240 \| 80.00% \| B`<br>`Riya \| 195 \| 65.00% \| C`<br>`Karan \| 125 \| 41.67% \| D` |
| 2 | Boundary / minimum | `Neha,100,100,100`<br>`Ravi,0,0,0` | 1 | `Neha \| 300 \| 100.00% \| A`<br>`Ravi \| 0 \| 0.00% \| F` |
| 3 | Invalid input | `Amit,85,abc,70` | – | `Invalid marks for Amit in Physics: 'abc'. Row skipped.` |
| 4 | Different valid scenario | Same CSV as Test Case 1 | 2 | `Mean %: 62.22 \| Median %: 65.00 \| Std Dev: 15.77`<br>`Topper: Aman (80.00%)`<br>`Subject averages: Maths 60.00, Physics 56.67, Chemistry 70.00`<br>Bar chart displayed |

✅ All four test cases pass.

> The standard deviation uses the **population** formula (`np.std`, `ddof=0`), which gives the expected value of 15.77.

## 🖥️ Sample Output

**Menu option 1**
```
Aman | 240 | 80.00% | B
Riya | 195 | 65.00% | C
Karan | 125 | 41.67% | D
```

**Menu option 2**
```
Mean %: 62.22 | Median %: 65.00 | Std Dev: 15.77
Topper: Aman (80.00%)
Subject averages: Maths 60.00, Physics 56.67, Chemistry 70.00
Bar chart displayed
```

**Charts**

![Bar Chart](charts/bar_chart.png)
![Histogram](charts/histogram.png)

## 🧠 How It Works

1. `load_data()` reads the CSV with Pandas and validates each row. Bad rows are reported and skipped.
2. Total, percentage and grade columns are added to the DataFrame; `get_grade()` maps a percentage to a grade.
3. `show_results()` prints the per-student result table.
4. `show_statistics()` computes mean, median and standard deviation with NumPy, finds the topper with `idxmax()`, calculates subject averages, and calls `plot_charts()`.
5. `plot_charts()` draws the bar chart and histogram with Matplotlib and saves them to `charts/`.

## 👤 Author

**Your Name** · Enrollment No: `XXXXXXXX`
GitHub: [@your-username](https://github.com/your-username)

*Developed for academic purposes as part of the university curriculum.*
