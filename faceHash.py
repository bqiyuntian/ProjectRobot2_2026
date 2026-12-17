import hashlib, os

def protect_template(face_id):
    raw_path = "face_%d.txt" % face_id
    with open(raw_path, "rb") as f:
        raw = f.read()
    digest = hashlib.sha256(raw).hexdigest()
    with open("face_%d.hash" % face_id, "w") as f:
        f.write(digest)
    os.remove(raw_path)
    return digest

for i in range(3):
    print("face", i, "hash:", protect_template(i))
