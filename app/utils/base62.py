import string

BASE62 = string.ascii_letters + string.digits

def encode_base62(num : int) -> str:
    if num == 0:
        return BASE62[0]
    
    result = ""
    base = len(BASE62)

    while num > 0:
        rem = num % base
        result = BASE62[rem] + result
        num = num // base

    return result
