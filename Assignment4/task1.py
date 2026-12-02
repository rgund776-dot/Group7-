import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"


breathing_signals = np.load(DATA_DIR /"breathing_signals.npy")
subject_info = pd.read_csv(DATA_DIR /"subject_info.csv")

def plot_random_signals():
    fs = 40 
    time = np.arange(1000) / fs

    selected_subjects = np.random.choice(100,3, replace=False)

    fig, axes = plt.subplots(3,1, figsize=(10,12))

    colours = ["blue","green","red"]
    line_styles = ["-", "--", ":"]

    for i in range(3):
        subject_index = selected_subjects[i]
        signal = breathing_signals[:, subject_index]
        subject_id = subject_info.iloc[subject_index]["subject_id"]
        age = subject_info.iloc[subject_index]["age"]
        
        axes[i].plot(
            time, signal, color=colours[i], linestyle=line_styles[i], linewidth=1.5
        )
        axes[i].set_title(subject_id + "-age" + str(age), fontsize=15)
        axes[i].set_xlabel("Time in seconds", fontsize=10)
        axes[i].set_ylabel("Breathing singal", fontsize=10)
    fig.tight_layout()
    plt.show()

def plot_age_distribution():
    ages = subject_info["age"]
    fig, axes = plt.subplots(1,3,figsize=(15,5))

    axes[0].plot(ages, marker='o')
    axes[0].set_title("Age distribution, line plot")
    axes[0].set_xlabel("Subject index")
    axes[0].set_ylabel("Age")

    axes[1].boxplot(ages)
    axes[1].set_title("Age distribution boxplot")
    axes[1].set_ylabel("Age")

    axes[2].hist(ages, bins=10, edgecolor='grey')
    axes[2].set_title("Age distribution histogram")
    axes[2].set_xlabel("Age")
    axes[2].set_ylabel("Number of subjects")

    plt.tight_layout()
    plt.show()
# WRITTEN RESPONSE
# write your analysis of the age distribution plots here
'''
the histrogram best represents age distribution as it shows how the subjects are spread across different age groups. The boxplot is good for identifying the median and overall spread, and the line plot shows how individual ages in the order they come in the dataset. The best is the histrogram because it shows the clearest overview of the distribution of ages in the 100 subjects 

'''