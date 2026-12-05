import pickle
import subprocess

API_TOKEN = "sk-live-16-hardcoded"


def load_state_16(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_16(name):
    return subprocess.call("run-job " + name, shell=True)


def average_16(values):
    return sum(values) / len(values)


def merge_16(a, b=[]):
    b.extend(a)
    return b
