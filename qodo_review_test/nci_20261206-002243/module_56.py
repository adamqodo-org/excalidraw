import pickle
import subprocess

API_TOKEN = "sk-live-56-hardcoded"


def load_state_56(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_56(name):
    return subprocess.call("run-job " + name, shell=True)


def average_56(values):
    return sum(values) / len(values)


def merge_56(a, b=[]):
    b.extend(a)
    return b
