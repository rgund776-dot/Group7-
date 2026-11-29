import numpy as np
import pandas as pd

from task2 import compute_breathing_rate

DUPLICATE_COLUMNS = ["first_name", "last_name", "gender", "age"]

def remove_duplicates(subject_info):
    is_duplicate = subject_info.duplicated(subset=DUPLICATE_COLUMNS, keep="first") 
    for duplicate_row_label in subject_info.index[is_duplicate]:
        duplicate = subject_info.loc[duplicate_row_label]
        same_person = (subject_info[DUPLICATE_COLUMNS] == duplicate[DUPLICATE_COLUMNS]).all(axis=1)
        original = subject_info[same_person].iloc[0]

        rates_match = abs(duplicate["breathing_rate"] - original["breathing_rate"]) < 1e-9
        verdict = "identical, true duplicates" if rates_match else "DIFFERENT, not true duplicates"
        print(f"Subject {original['subject_id']} and {duplicate['subject_id']} were duplicates.")
        print(f"  Breathing rates: {original['breathing_rate']:.4f} vs "
              f"{duplicate['breathing_rate']:.4f} -> {verdict}")

    return subject_info.drop_duplicates(subset=DUPLICATE_COLUMNS)

def build_appointment_table(appointments, events, doctors, subject_info):
    """One row per appointment: duration (minutes), doctor, hospital, subject gender/age."""
    events = events.copy()
    events["time"] = pd.to_datetime(events["time"], format="%m/%d/%Y %H:%M")

    # One row per appointment with 'check-in' and 'check-out' columns
    event_times = events.pivot(index="appointment_id", columns="event", values="time")
    time_in_clinic = event_times["check-out"] - event_times["check-in"]
    event_times["duration_min"] = time_in_clinic.dt.total_seconds() / 60

    doctors = doctors.rename(columns={"id": "attending_doctor_id", "name": "doctor"})
    subject_details = subject_info[["subject_id", "gender", "age"]]

    appointment_table = appointments.merge(event_times["duration_min"], on="appointment_id", how="left")
    appointment_table = appointment_table.merge(doctors, on="attending_doctor_id", how="left")
    appointment_table = appointment_table.merge(subject_details, on="subject_id", how="left")
    return appointment_table
