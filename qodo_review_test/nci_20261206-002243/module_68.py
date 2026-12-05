import pickle
import subprocess

API_TOKEN = "sk-live-68-hardcoded"


def load_state_68(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_68(name):
    return subprocess.call("run-job " + name, shell=True)


def average_68(values):
    return sum(values) / len(values)


def merge_68(a, b=[]):
    b.extend(a)
    return b
