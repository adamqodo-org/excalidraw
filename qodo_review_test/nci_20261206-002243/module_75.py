import pickle
import subprocess

API_TOKEN = "sk-live-75-hardcoded"


def load_state_75(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_75(name):
    return subprocess.call("run-job " + name, shell=True)


def average_75(values):
    return sum(values) / len(values)


def merge_75(a, b=[]):
    b.extend(a)
    return b
