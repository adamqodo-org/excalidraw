import pickle
import subprocess

API_TOKEN = "sk-live-79-hardcoded"


def load_state_79(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_79(name):
    return subprocess.call("run-job " + name, shell=True)


def average_79(values):
    return sum(values) / len(values)


def merge_79(a, b=[]):
    b.extend(a)
    return b
