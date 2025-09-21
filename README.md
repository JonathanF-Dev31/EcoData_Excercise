# EcoData Parallelism Exercise

This project demonstrates **parallel and sequential data processing in Python** using the `multiprocessing` library. The main goal is to compare execution times between sequential and parallel approaches when calculating an "Eco Index" from environmental sensor data (Temperature, Humidity, CO₂).

---

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <https://github.com/user/EcoData_Excercise.git>
cd ECODATA_EXCERSICE
```

### 2. Create a Virtual Environment

It is recommended to use a virtual environment to isolate dependencies.

``` bash
# Create virtual environment
python3 -m venv env

# Activate it
source env/bin/activate   # On macOS/Linux
env\Scripts\activate      # On Windows
```
### 3. Install Requirements
```bash
pip install -r requirements.txt
```

## Running the Application

To start the Streamlit application:
```bash
streamlit run app.py
```

After running the command, open your browser at:

- Local: http://localhost:8501

- Network: http://<your-ip>:8501

## What the Application Does

The application is built with Streamlit and provides an interactive interface.
When you open it, you will see:

1. **Parameter Input**

- Number of records to generate (e.g., 100,000 – 1,000,000).

- Number of splits (parallel chunks) for processing. 

2. **Data Generation**

The app creates a dataset with simulated sensor data:

- Temperature (°C)

- Humidity (%)

- CO₂ (ppm)

3. **Eco Index Calculation**

It then computes an Eco Index using the formula:

```bash
Index = (Temperature * 0.4) + (Humidity * 0.3) + (CO₂ * 0.3)
```
Two approaches are compared:

1. **Sequential Execution** – One process handles the entire dataset.

2. **Parallel Execution** – The dataset is split into parts, and multiple processes calculate results simultaneously using Python’s `multiprocessing.Pool`.

## Results (from experiment)

Example with **1,000,000** rows and **4 splits**:

- **Sequential time:** `22.23 sec`

- **Parallel time:** `6.89 sec`

- **Speedup:** `3.23x`

## Report Answers
### 1. How was multiprocessing used?

We divided the dataset into chunks using `numpy.array_split()`. Each chunk was processed independently in parallel using `Pool.map()`, where a helper function (`calculate_indices`) computed the Eco Index for its portion of the data.

### 2. Comparison of execution times

- Sequential execution took **22.23 seconds**.

- Parallel execution reduced this to **6.89 seconds**.

- The observed **speedup was 3.23x**, showing significant performance improvement with parallelism.

### 3. Reflection: When does parallelism help?

### Problems that benefit:

- Large, independent, and computationally heavy tasks (like processing millions of rows).

- Scenarios where each element can be processed without waiting for others.

### Problems that do not benefit:

- Small datasets where overhead of process creation dominates.

- Highly dependent tasks that require sequential steps.

- I/O-bound tasks where multiprocessing may not improve performance.

---

## Conclusion

This experiment shows **that parallel processing can dramatically reduce computation time** when dealing with large datasets and independent tasks. However, it also highlights that for small or unbalanced workloads, parallelism may introduce unnecessary overhead.