import numpy as np
import matplotlib.pyplot as plt

def visualize_clt(population_size=100000, sample_size=30, num_samples=1000):
    """
    Creates and saves a visualization of the Central Limit Theorem.
    """
    # Create a non-normal population (we'll use an exponential distribution)
    # This simulates a skewed real-world dataset.
    population = np.random.exponential(scale=2.0, size=population_size)

    # Collect the means of many random samples from the population
    sample_means = []
    for _ in range(num_samples):
        sample = np.random.choice(population, size=sample_size)
        sample_means.append(np.mean(sample))

    # --- Plotting the results ---
    plt.style.use('seaborn-v0_8-whitegrid')
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5), sharey=True)
    
    # 1. Plot the population distribution
    ax1.hist(population, bins=50, density=True, color='skyblue', edgecolor='black')
    ax1.set_title(f'Population Distribution\n(Exponential, Skewed)')
    ax1.set_xlabel('Value')
    ax1.set_ylabel('Density')

    # 2. Plot the sampling distribution of the mean
    ax2.hist(sample_means, bins=30, density=True, color='salmon', edgecolor='black')
    ax2.set_title(f'Sampling Distribution of the Mean\n(n={sample_size})')
    ax2.set_xlabel('Sample Mean')

    fig.suptitle('Central Limit Theorem Visualization', fontsize=16)
    plt.tight_layout(rect=[0, 0.03, 1, 0.95]) # Adjust layout to make room for suptitle

    # Save the plot to a file
    output_filename = 'clt_visualization.png'
    plt.savefig(output_filename)
    
    print(f"✅ Visualization saved as '{output_filename}'")

if __name__ == "__main__":
    visualize_clt()