import pickle
import subprocess

API_TOKEN = "sk-live-18-hardcoded"


def load_state_18(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_18(name):
    return subprocess.call("run-job " + name, shell=True)


def average_18(values):
    return sum(values) / len(values)


def merge_18(a, b=[]):
    b.extend(a)
    return b
