import hashlib
def hash_file (path):
    hasher = hashlib.sha256 ()
    with open (path,"rb") as file:
         hasher.update (file.read())
    return hasher.hexdigest()  
def save_baseline(path):
    baseline_path = path + ".sha256"
    fingerprint = hash_file(path)
    with open(baseline_path, "w") as baseline_file: 
        baseline_file.write(fingerprint)
def check_baseline(path):
    baseline_path = path + ".sha256" 
    with open(baseline_path, "r") as baseline_file:
        expected = baseline_file.read().strip()
    current = hash_file(path)
    return current == expected
