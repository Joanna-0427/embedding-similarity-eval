import json
import hashlib as hb


def make_key(inputs,model):
    model = model
    h = hb.sha256(json.dumps(inputs,ensure_ascii=False).encode('utf-8')).hexdigest()
    return f"{model}|V1|{h}"
