# Central Limit Theorem (CLT) Visualizer

## 🎯 Objective

This project is a command-line tool for visually demonstrating the Central Limit Theorem (CLT). The script shows that the sampling distribution of the sample mean will be approximately normally distributed (a bell curve), regardless of the shape of the original population's distribution.

For this simulation, we use a heavily skewed **exponential distribution** for the population to make the results of the CLT more striking and clear.

## 📈 The Visualization

The script generates a PNG image with two histograms:

1.  **Population Distribution**: Shows the original, skewed exponential distribution from which samples are drawn.
2.  **Sampling Distribution of the Mean**: Shows the distribution of the means of thousands of samples taken from the population. As predicted by the CLT, this distribution approximates a normal (Gaussian) distribution.

![CLT Visualization](clt_visualization_n30_s1000.png)

## 🛠️ How to Run

This script is run from the command line and accepts arguments to control the simulation parameters.

### Prerequisites
- Python 3
- `numpy`
- `matplotlib`

### Installation

1.  Clone the repository and navigate into the project directory.
2.  Create and activate a virtual environment:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: .\venv\Scripts\activate
    ```
3.  Install the required libraries:
    ```bash
    pip install -r requirements.txt
    ```

### Execution & Examples

You can control the **sample size** (`-n` or `--sample_size`) and the **number of samples** (`-s` or `--num_samples`). The output filename is generated dynamically based on these parameters.

**1. Run with default parameters (n=30, s=1000):**
```bash
python clt_visualizer.py
```
> Generates `clt_visualization_n30_s1000.png`

**2. Run with a very small sample size to see a skewed result:**
```bash
python clt_visualizer.py --sample_size 3
```
> Generates `clt_visualization_n3_s1000.png`

**3. Run with a large sample size for a smoother curve:**
```bash
python clt_visualizer.py -n 100
```
> Generates `clt_visualization_n100_s1000.png`

**4. Run with a large sample size and many simulations for high accuracy:**
```bash
python clt_visualizer.py -n 100 -s 20000
```
> Generates `clt_visualization_n100_s20000.png`