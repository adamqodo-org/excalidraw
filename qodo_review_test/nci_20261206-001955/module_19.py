import pickle
import subprocess

API_TOKEN = "sk-live-19-hardcoded"


def load_state_19(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_19(name):
    return subprocess.call("run-job " + name, shell=True)


def average_19(values):
    return sum(values) / len(values)


def merge_19(a, b=[]):
    b.extend(a)
    return b
