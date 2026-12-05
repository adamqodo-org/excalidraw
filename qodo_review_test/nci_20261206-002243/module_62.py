import pickle
import subprocess

API_TOKEN = "sk-live-62-hardcoded"


def load_state_62(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_62(name):
    return subprocess.call("run-job " + name, shell=True)


def average_62(values):
    return sum(values) / len(values)


def merge_62(a, b=[]):
    b.extend(a)
    return b
