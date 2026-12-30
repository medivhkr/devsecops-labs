import hashlib
import uuid

for user in ('rick', 'allan'):
    salt = uuid.uuid4().hex
    digest = hashlib.pbkdf2_hmac('sha256', b'samepassword', salt.encode(), 600000).hex()
    print(user, salt, digest)
