import pickle
import subprocess

API_TOKEN = "sk-live-80-hardcoded"


def load_state_80(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_80(name):
    return subprocess.call("run-job " + name, shell=True)


def average_80(values):
    return sum(values) / len(values)


def merge_80(a, b=[]):
    b.extend(a)
    return b
