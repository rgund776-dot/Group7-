import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"

SAMPLING_FREQUENCY_HZ = 40
NUMBER_OF_SUBJECTS_TO_PLOT = 3
PANEL_COLORS = ["tab:blue", "tab:red", "tab:green"]
PANEL_LINE_STYLES = ["-", "--", "-."]

breathing_signals = np.load(DATA_DIR /"breathing_signals.npy")
subject_info = pd.read_csv(DATA_DIR /"subject_info.csv")

def plot_random_signals():
    number_of_samples, number_of_subjects = breathing_signals.shape
    time_seconds = np.arange(number_of_samples) / SAMPLING_FREQUENCY_HZ

    random_generator = np.random.default_rng()
    chosen_subjects = random_generator.choice(
        number_of_subjects, size=NUMBER_OF_SUBJECTS_TO_PLOT, replace=False
    )

    figure, panels = plt.subplots(3, 1, figsize=(11, 10), sharex=True)
    for panel, subject_number, color, line_style in zip( panels, chosen_subjects, PANEL_COLORS, PANEL_LINE_STYLES):
        subject = subject_info.iloc[subject_number]
        panel.plot(time_seconds, breathing_signals[:, subject_number],
                   color=color, linestyle=line_style, linewidth=2)
        panel.set_title(f"{subject['subject_id']} — Age {subject['age']}", fontsize=16)
        panel.set_ylabel("Breathing signal", fontsize=14)
        panel.tick_params(labelsize=12)
        panel.grid(alpha=0.3)

    panels[-1].set_xlabel("Time (s)", fontsize=14)
    return figure

def plot_age_distribution():
    ages = subject_info["age"]
    subject_index = np.arange(len(ages))
    figure, (line_panel, box_panel, histogram_panel) = plt.subplots(1, 3, figsize=(17, 5))

    # Line plot: age of each subject in file order
    line_panel.plot(subject_index, ages, color="tab:blue", linewidth=1.5)
    line_panel.set_xlabel("Subject index", fontsize=13)
    line_panel.set_ylabel("Age (years)", fontsize=13)
    line_panel.set_title("Age Distribution — Line Plot", fontsize=14)

    # Boxplot: median, quartiles and range
    box_panel.boxplot(ages, patch_artist=True, boxprops=dict(facecolor="lightsalmon"))
    box_panel.set_xlabel("All subjects", fontsize=13)
    box_panel.set_ylabel("Age (years)", fontsize=13)
    box_panel.set_xticks([])
    box_panel.set_title("Age Distribution — Boxplot", fontsize=14)

    # Histogram: how many subjects fall in each age range
    histogram_panel.hist(ages, bins=14, color="tab:green", edgecolor="black")
    histogram_panel.set_xlabel("Age (years)", fontsize=13)
    histogram_panel.set_ylabel("Number of subjects", fontsize=13)
    histogram_panel.set_title("Age Distribution — Histogram", fontsize=14)

    figure.tight_layout()
    return figure
# WRITTEN RESPONSE
# write your analysis of the age distribution plots here