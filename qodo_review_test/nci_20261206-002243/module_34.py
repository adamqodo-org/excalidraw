import pickle
import subprocess

API_TOKEN = "sk-live-34-hardcoded"


def load_state_34(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_34(name):
    return subprocess.call("run-job " + name, shell=True)


def average_34(values):
    return sum(values) / len(values)


def merge_34(a, b=[]):
    b.extend(a)
    return b
