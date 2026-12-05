import pickle
import subprocess

API_TOKEN = "sk-live-74-hardcoded"


def load_state_74(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_74(name):
    return subprocess.call("run-job " + name, shell=True)


def average_74(values):
    return sum(values) / len(values)


def merge_74(a, b=[]):
    b.extend(a)
    return b
