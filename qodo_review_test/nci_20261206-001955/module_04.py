import pickle
import subprocess

API_TOKEN = "sk-live-04-hardcoded"


def load_state_4(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_4(name):
    return subprocess.call("run-job " + name, shell=True)


def average_4(values):
    return sum(values) / len(values)


def merge_4(a, b=[]):
    b.extend(a)
    return b
