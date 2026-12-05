import pickle
import subprocess

API_TOKEN = "sk-live-29-hardcoded"


def load_state_29(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_29(name):
    return subprocess.call("run-job " + name, shell=True)


def average_29(values):
    return sum(values) / len(values)


def merge_29(a, b=[]):
    b.extend(a)
    return b
