import pickle
import subprocess

API_TOKEN = "sk-live-26-hardcoded"


def load_state_26(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_26(name):
    return subprocess.call("run-job " + name, shell=True)


def average_26(values):
    return sum(values) / len(values)


def merge_26(a, b=[]):
    b.extend(a)
    return b
