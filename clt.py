import numpy as np
import matplotlib.pyplot as plt
import argparse # Import the argparse library

def visualize_clt(population_size, sample_size, num_samples):
    """
    Creates and saves a visualization of the Central Limit Theorem
    using the provided parameters.
    """
    # Create a non-normal population (exponential distribution)
    population = np.random.exponential(scale=2.0, size=population_size)

    # Collect the means of many random samples
    sample_means = []
    for _ in range(num_samples):
        sample = np.random.choice(population, size=sample_size)
        sample_means.append(np.mean(sample))

    # --- Plotting the results ---
    plt.style.use('seaborn-v0_8-whitegrid')
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5), sharey=True)
    
    # 1. Plot the population distribution
    ax1.hist(population, bins=50, density=True, color='skyblue', edgecolor='black')
    ax1.set_title(f'Population Distribution\n(Exponential)')
    ax1.set_xlabel('Value')
    ax1.set_ylabel('Density')

    # 2. Plot the sampling distribution of the mean
    ax2.hist(sample_means, bins=30, density=True, color='salmon', edgecolor='black')
    # Update title to be dynamic
    ax2.set_title(f'Sampling Distribution of the Mean\n(Sample Size n={sample_size})')
    ax2.set_xlabel('Sample Mean')

    fig.suptitle('Central Limit Theorem Visualization', fontsize=16)
    plt.tight_layout(rect=[0, 0.03, 1, 0.95])

    # Make the output filename dynamic to not overwrite previous runs
    output_filename = f'clt_visualization_n{sample_size}_s{num_samples}.png'
    plt.savefig(output_filename)
    
    print(f"✅ Visualization saved as '{output_filename}'")

if __name__ == "__main__":
    # 1. Create the parser
    parser = argparse.ArgumentParser(
        description="Visualize the Central Limit Theorem."
    )

    # 2. Add arguments
    parser.add_argument(
        '-n', '--sample_size', 
        type=int, 
        default=30, 
        help='The size of each sample drawn from the population (default: 30)'
    )
    parser.add_argument(
        '-s', '--num_samples', 
        type=int, 
        default=1000, 
        help='The number of samples to draw (default: 1000)'
    )

    # 3. Parse the arguments
    args = parser.parse_args()

    # 4. Call the function with the arguments from the command line
    # We can keep population_size fixed as it's less interesting to change
    visualize_clt(
        population_size=100000, 
        sample_size=args.sample_size, 
        num_samples=args.num_samples
    )