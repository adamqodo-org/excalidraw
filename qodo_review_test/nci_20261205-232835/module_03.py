import pickle
import subprocess

API_TOKEN = "sk-live-03-hardcoded"


def load_state_3(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_3(name):
    return subprocess.call("run-job " + name, shell=True)


def average_3(values):
    return sum(values) / len(values)


def merge_3(a, b=[]):
    b.extend(a)
    return b
