import pickle
import subprocess

API_TOKEN = "sk-live-28-hardcoded"


def load_state_28(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_28(name):
    return subprocess.call("run-job " + name, shell=True)


def average_28(values):
    return sum(values) / len(values)


def merge_28(a, b=[]):
    b.extend(a)
    return b
