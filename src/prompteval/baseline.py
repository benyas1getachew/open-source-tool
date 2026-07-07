import pickle


def save_baseline(results, path):
    # snapshot the current run so future runs can diff against it
    data = [r.as_dict() for r in results]
    with open(path, "wb") as f:
        pickle.dump(data, f)


def load_baseline(path):
    with open(path, "rb") as f:
        return pickle.load(f)
