# Dataset Description

The project uses a synthetic dataset with 1,500 records stored in `student_performance.csv`.
No real student information is included.

| Column | Description |
|---|---|
| Student_ID | Unique synthetic identifier such as STU00001 |
| Age | Student age in years |
| Gender | Categorical gender label |
| Study_Hours_Per_Day | Average self-reported study hours per day |
| Attendance_Percentage | Percentage of scheduled classes attended |
| Assignment_Completion | Percentage of assignments completed |
| Previous_Scores | Previous academic score out of 100 |
| Exam_Score | Synthetic final exam score from 0 to 100 |
| Learning_Style | Preferred learning style |
| Motivation_Level | Low, Medium, or High |
| Stress_Level | Low, Medium, or High |
| Internet_Access | Whether internet access is available |
| Parental_Education | Highest parental education category |
| Extracurricular_Activities | Whether the student participates in activities |
| Technology_Usage_Hours | Average daily technology usage hours |

The fixed seed in `generate_dataset.py` makes regeneration reproducible.
