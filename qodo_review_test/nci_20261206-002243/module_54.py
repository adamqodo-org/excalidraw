import pickle
import subprocess

API_TOKEN = "sk-live-54-hardcoded"


def load_state_54(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_54(name):
    return subprocess.call("run-job " + name, shell=True)


def average_54(values):
    return sum(values) / len(values)


def merge_54(a, b=[]):
    b.extend(a)
    return b
