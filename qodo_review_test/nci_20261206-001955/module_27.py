import pickle
import subprocess

API_TOKEN = "sk-live-27-hardcoded"


def load_state_27(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_27(name):
    return subprocess.call("run-job " + name, shell=True)


def average_27(values):
    return sum(values) / len(values)


def merge_27(a, b=[]):
    b.extend(a)
    return b
