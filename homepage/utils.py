import hashlib
import json

def generate_checksum(params, merchant_key):
    keys = sorted(params.keys())
    data = ''
    for key in keys:
        data += f'{key}:{params[key]}|'
    data += merchant_key
    return hashlib.sha256(data.encode()).hexdigest()

def verify_checksum(params, merchant_key, checksum):
    generated = generate_checksum(params, merchant_key)
    return generated == checksum
