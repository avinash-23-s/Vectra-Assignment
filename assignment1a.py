import pandas as pd
import numpy as np

# 1. Load the Data
df = pd.read_excel("student.xlsx")   # input file

subjects = ["Math", "Physics", "Chemistry", "Biology"]

# 2. Vectorized Computations
df["Total"] = df[subjects].sum(axis=1)
df["Average"] = df[subjects].mean(axis=1)

# Grades using np.select (with default to avoid error)
conditions = [
    df["Average"] >= 90,
    (df["Average"] >= 75) & (df["Average"] < 90),
    (df["Average"] >= 60) & (df["Average"] < 75),
    df["Average"] < 60
]
grades = ["A", "B", "C", "F"]
df["Grade"] = np.select(conditions, grades, default="F")

# 3. Find Top Performers per Subject
top_performers = {}
for subj in subjects:
    top_performers[subj] = df.nlargest(3, subj)[["StudentID", "Name", subj]]

# Convert top performers into one dataframe
top_df = pd.concat(
    {subj: top_performers[subj] for subj in subjects},
    names=["Subject"]
).reset_index(level=0)

# 4 & 5. Save Results Back to Excel with Chart
with pd.ExcelWriter("results.xlsx", engine="xlsxwriter") as writer:
    # Write summary
    df[["StudentID", "Name", "Total", "Average", "Grade"]].to_excel(
        writer, sheet_name="Summary", index=False
    )
    # Write top performers
    top_df.to_excel(writer, sheet_name="Top Performers", index=False)

    workbook  = writer.book
    worksheet = writer.sheets["Summary"]

    # Average marks per subject
    avg_subject = df[subjects].mean()

    # Add chart
    chart = workbook.add_chart({"type": "column"})
    chart.add_series({
        "name": "Average Marks",
        "categories": ["Summary", len(df)+3, 0, len(df)+3, len(subjects)-1],
        "values": [ "Summary", len(df)+3, 1, len(df)+3, len(subjects) ],
    })

    # Write averages to worksheet below the data
    row_start = len(df) + 3
    worksheet.write_row(row_start, 0, ["Subject"] + subjects)
    worksheet.write_row(row_start+1, 0, ["Average"] + avg_subject.tolist())

    chart.set_title({"name": "Average Marks per Subject"})
    chart.set_x_axis({"name": "Subjects"})
    chart.set_y_axis({"name": "Marks"})

    worksheet.insert_chart("H2", chart)
