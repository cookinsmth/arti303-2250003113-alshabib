# AI usage log

**Fatim Mohammed Alshabib · 2250003113 · AI01**

AI assistant used: **Claude (Anthropic)**. It was used to help complete the labs; the AI checkpoint entries below record each lab's exact prompt, what the assistant produced, and what checking it showed.

## Lab 01 – Environment & Python Basics

- **Date:** 2026-12-09
- **Pattern:** Generate and verify
- **Prompt (exact):** "Write a Python program that stores a person's name and age as variables and prints a sentence combining them."
- **What it produced:** A three-line program: `name = "Alice"`, `age = 30`, and an f-string `print`. It ran and printed "Alice is 30 years old."
- **What I checked / found:** It is correct and readable. It hard-codes the values (no `input()`), and `age` is an `int`, so it would need `str()` without the f-string.
- **Where:** `notebooks/lab01.ipynb`, AI checkpoint section

## Lab 02 – Lists, Tuples, Sets & Dictionaries

- **Date:** 2026-12-09
- **Pattern:** Compare and choose
- **Prompt (exact):** "Write a Python function that removes duplicate values from a list."
- **What it produced:** `list(dict.fromkeys(items))`, which gave `[3, 1, 2]` for `[3, 1, 2, 3, 1]`. The common alternative `list(set(items))` gave `[1, 2, 3]`.
- **What I checked / found:** Both remove duplicates, but `set` loses the original order. I used the order-preserving version because the prompt never said whether order mattered.
- **Where:** `notebooks/lab02.ipynb`, AI checkpoint section

## Lab 05 – Pandas: Making Broken Data Trustworthy

- **Date:** 2026-12-09
- **Pattern:** Check what it assumed
- **Prompt (exact):** "Write Python code using pandas to clean a CSV file of student records and handle missing values."
- **What it produced:** `clean_student_records()`: tidies column names, strips text, drops duplicates, fills numeric gaps with the median and text gaps with "Unknown", writes `data/students_clean_ai.csv`.
- **What I checked / found:** It ran without errors, but `gpa` stayed text, `ce`/`cs` and six spellings of gender were not standardised, and a missing credit value was invented (83.0). It still had 12 rows. Running is not the same as clean.
- **Where:** `notebooks/lab05.ipynb`, AI checkpoint section

## Lab 06 – Data Visualization & EDA

- **Date:** 2026-12-09
- **Pattern:** Check what the chart claims
- **Prompt (exact):** "Using pandas and matplotlib, make a chart showing which department is best at GPA. The data is in data/students_eda.csv with columns student_id, dept, study_hours, attendance, phone_hours, gpa."
- **What it produced:** A bar chart of mean GPA per department, sorted, with CE in green and the title "Best department by average GPA: CE".
- **What I checked / found:** The y axis starts at 0 and the axes are labelled, but the chart hides spread and group sizes. CE 3.15 vs BME 3.11 vs CS 2.96 with overlapping 95% intervals (about ±0.15), so calling CE "best" is not supported.
- **Where:** `notebooks/lab06.ipynb`, AI checkpoint section

## Lab 07 – Data Preprocessing for AI

- **Date:** 2026-12-09
- **Pattern:** Check where it split
- **Prompt (exact):** "Write Python code using scikit-learn to preprocess a dataset for machine learning: scale the numeric columns, one-hot encode the categorical columns, fill missing values, and split into train and test. The data is in data/students_prep.csv with columns student_id, dept, study_mode, study_hours, attendance, phone_hours, credit_load, gpa, at_risk (the target)."
- **What it produced:** A `ColumnTransformer` with a median-impute + scale pipeline and a one-hot pipeline, fitted after a stratified 80/20 split.
- **What I checked / found:** No preprocessing leak: the scaler saw 160 rows, the training set only. But it kept `gpa` as a feature, and `at_risk` is defined from GPA, so that is a column leak.
- **Where:** `notebooks/lab07.ipynb`, AI checkpoint section

## Lab 08 – PyTorch Tensors and Data Loading

- **Date:** 2026-12-09
- **Pattern:** Read the docs, then validate the code
- **Prompt (exact):** "Write a PyTorch Dataset class that reads data/students_ready.csv (feature columns study_hours, attendance, phone_hours, credit_load and a label column at_risk), and a DataLoader with batch size 32."
- **What it produced:** `StudentRiskDataset` with `__len__`/`__getitem__`, converting to tensors once in `__init__`, and a shuffled `DataLoader`.
- **What I checked / found:** dtypes were correct (float32 features, int64 labels) because it set them explicitly. It shuffles, and `drop_last=False` leaves a last batch of 8 (200 = 6 x 32 + 8).
- **Where:** `notebooks/lab08.ipynb`, AI checkpoint section

## Lab 09 – Computing, Serialization, Autograd & Memory

- **Date:** 2026-12-09
- **Pattern:** Validate a benchmark
- **Prompt (exact):** "Write PyTorch code that compares how long a matrix multiplication takes on the CPU and on the GPU."
- **What it produced:** A `benchmark_matmul` function with a warm-up run, `perf_counter`, 10 repeats, and `torch.cuda.synchronize()` for CUDA.
- **What I checked / found:** This computer has no GPU, so only the CPU ran (about 56 ms per 2048 x 2048 product). It only synchronises for CUDA (not MPS), times one size only, and leaves out the copy to the device.
- **Where:** `notebooks/lab09.ipynb`, AI checkpoint section

## Lab 11 – Image and Video Processing

- **Date:** 2026-12-09
- **Pattern:** The validator says yes. Now look.
- **Prompt (exact):** "Write a Python function `load_folder(folder)` using OpenCV and PyTorch that loads every image in a folder and returns one batch tensor for a neural network that expects 224x224 RGB images with values between 0 and 1."
- **What it produced:** `load_folder`: reads each image, converts BGR to RGB, resizes to 224 x 224, scales to 0-1, and stacks them into a (6, 3, 224, 224) float32 tensor.
- **What I checked / found:** My validator found no problems, but the pictures show squashed and stretched images (no centre crop), a dark image still dark, a noisy one still noisy, and a blurry upscaled thumbnail.
- **Where:** `notebooks/lab11.ipynb`, AI checkpoint section

## Lab 12 – Sequential Data: From a Messy Recording to Model-Ready Windows

- **Date:** 2026-12-09
- **Pattern:** The shape looks right. Is the data?
- **Prompt (exact):** "Write a Python function `prepare_signal(csv_path, window_seconds)` that loads a sensor recording CSV with a `timestamp` column and an `ecg_mv` column, cuts it into fixed-length windows for a machine learning model, and splits them into train and test sets. Return `train, test`."
- **What it produced:** Sorts and de-duplicates the timestamps, interpolates missing values, estimates the rate, cuts non-overlapping 5 s windows and splits them at random: train (9, 1280), test (2, 1280).
- **What I checked / found:** The shapes are right, but the 0.5 s gap is silently interpolated, 0.30 mV of 60 Hz hum remains (no filter), and the random split puts neighbouring windows in train and test, so a test score would be too optimistic.
- **Where:** `notebooks/lab12.ipynb`, AI checkpoint section
