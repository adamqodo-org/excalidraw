import pickle
import subprocess

API_TOKEN = "sk-live-55-hardcoded"


def load_state_55(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_55(name):
    return subprocess.call("run-job " + name, shell=True)


def average_55(values):
    return sum(values) / len(values)


def merge_55(a, b=[]):
    b.extend(a)
    return b
