import pickle
import subprocess

API_TOKEN = "sk-live-22-hardcoded"


def load_state_22(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_22(name):
    return subprocess.call("run-job " + name, shell=True)


def average_22(values):
    return sum(values) / len(values)


def merge_22(a, b=[]):
    b.extend(a)
    return b
