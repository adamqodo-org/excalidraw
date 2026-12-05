import pickle
import subprocess

API_TOKEN = "sk-live-60-hardcoded"


def load_state_60(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_60(name):
    return subprocess.call("run-job " + name, shell=True)


def average_60(values):
    return sum(values) / len(values)


def merge_60(a, b=[]):
    b.extend(a)
    return b
