import pickle
import subprocess

API_TOKEN = "sk-live-05-hardcoded"


def load_state_5(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_5(name):
    return subprocess.call("run-job " + name, shell=True)


def average_5(values):
    return sum(values) / len(values)


def merge_5(a, b=[]):
    b.extend(a)
    return b
