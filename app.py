import streamlit as st
import time
from eco_data_class import EcoDataExcercise

# Title of the Streamlit app
st.title("EcoData Parallelism Experiment 🌍⚡")

# Input: number of rows for the dataset
n = st.number_input(
    "Number of rows in DataFrame", 
    min_value=10_000, 
    max_value=10_000_000, 
    step=100_000, 
    value=1_000_000
)

# Input: number of parts for parallel processing
parts = st.number_input(
    "Number of splits (parallel parts)", 
    min_value=1, 
    max_value=16, 
    value=4
)

# When the user clicks the button, the experiment runs
if st.button("Run Experiment"):
    # Create an EcoData experiment object with 'n' rows
    eco = EcoDataExcercise(n)

    # ------------------------
    # Sequential execution
    # ------------------------
    start = time.time()  # Start time
    eco.calculate_indeces_sequentially()  # Run sequential calculation
    eco.time_sequential = time.time() - start  # Store elapsed time

    # ------------------------
    # Parallel execution
    # ------------------------
    start = time.time()  # Start time
    eco.calculate_indices_parallel(parts)  # Run parallel calculation
    eco.time_parallel = time.time() - start  # Store elapsed time

    # Compute speedup (sequential time / parallel time)
    eco.speedup = eco.time_sequential / eco.time_parallel

    # Display results in the Streamlit app
    st.write(f"Sequential time: {eco.time_sequential:.2f} sec")
    st.write(f"Parallel time: {eco.time_parallel:.2f} sec")
    st.write(f"Speedup: {eco.speedup:.2f}x")
