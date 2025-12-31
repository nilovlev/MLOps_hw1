import os
import matplotlib.pyplot as plt

def save_scores_plot(scores, output_dir):
    plt.hist(scores, bins=50, density=True)
    plt.title('Scores Distribution')
    plt.xlabel('Score')
    plt.ylabel('Frequency')

    plt.savefig(os.path.join(output_dir, 'scores_plot.png'))
    plt.close()
