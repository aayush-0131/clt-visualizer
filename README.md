# Central Limit Theorem (CLT) Visualizer

## 🎯 Objective

This project provides a Python script to visually demonstrate the Central Limit Theorem (CLT), a fundamental concept in statistics and probability theory. The script shows that the sampling distribution of the sample mean will be approximately normally distributed, regardless of the shape of the original population distribution.

For this simulation, we use an **exponential distribution** for the population, which is heavily skewed, to make the results of the CLT more striking.

## 📈 The Visualization

The script generates a plot with two histograms:

1.  **Population Distribution**: Shows the original, skewed exponential distribution from which samples are drawn.
2.  **Sampling Distribution of the Mean**: Shows the distribution of the means of thousands of samples taken from the population. As predicted by the CLT, this distribution approximates a normal (Gaussian) bell curve.

### Example Output

![CLT Visualization](clt_visualization.png)

## 🛠️ How to Run

### Prerequisites
- Python 3
- `numpy`
- `matplotlib`

### Installation

1.  Clone the repository.
2.  Install the required libraries:
    ```bash
    pip install numpy matplotlib
    ```

### Execution

Run the script from your terminal:
```bash
python clt_visualizer.py
```
This will execute the simulation and save the resulting plot as `clt_visualization.png` in the project directory.