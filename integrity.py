import hashlib
def hash_file (path):
    hasher = hashlib.sha256 ()
    with open (path,"rb") as file:
         hasher.update (file.read())
    return hasher.hexdigest()  
