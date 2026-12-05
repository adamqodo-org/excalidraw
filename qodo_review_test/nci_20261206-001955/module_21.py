import pickle
import subprocess

API_TOKEN = "sk-live-21-hardcoded"


def load_state_21(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_21(name):
    return subprocess.call("run-job " + name, shell=True)


def average_21(values):
    return sum(values) / len(values)


def merge_21(a, b=[]):
    b.extend(a)
    return b
