import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"

from task2 import compute_breathing_rate

breathing_signals = np.load(DATA_DIR /"breathing_signals.npy")
subject_info = pd.read_csv(DATA_DIR /"subject_info.csv")

number_of_subjects = breathing_signals.shape[1]
number_of_subjects = breathing_signals.shape[1]
subject_info["breathing_rate"] = [
    compute_breathing_rate(breathing_signals[:, subject_number])
    for subject_number in range(number_of_subjects)
]


def plot_age_vs_rate():
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.scatter(subject_info["age"], subject_info["breathing_rate"],
                  color="tab:purple", edgecolor="black", alpha=0.8)
    ax.set_xlabel("Age (years)", fontsize=14)
    ax.set_ylabel("Breathing rate (breaths per minute)", fontsize=14)
    ax.set_title("Breathing Rate vs. Age", fontsize=16)
    ax.grid(alpha=0.3)
    return fig

# WRITTEN RESPONSE
# write your comments on the plot here

'''
Breathing rate clearly decreases as age increases. The points fall almost exactly on a straight downward line. The youngest subjects (under 18) breathe about 26 breaths per minute on average, while subjects over 40 breathe about 17 breaths per minute. There are no obvious outliers and almost no scatter around the trend.
'''