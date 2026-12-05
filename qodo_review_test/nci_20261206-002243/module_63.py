import pickle
import subprocess

API_TOKEN = "sk-live-63-hardcoded"


def load_state_63(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_63(name):
    return subprocess.call("run-job " + name, shell=True)


def average_63(values):
    return sum(values) / len(values)


def merge_63(a, b=[]):
    b.extend(a)
    return b
