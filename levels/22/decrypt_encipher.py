import base64,hashlib,binascii,hmac,sys
from Crypto.Cipher import AES
from Crypto.Util import Counter
def decrypt(password,ciphertext):
    ct=''.join(ciphertext.split())[5:-5]
    c_hmac=ct[:40]; salt=ct[64:72].encode(); raw=base64.b64decode(ct[72:])
    nonce,body=raw[:8],raw[8:]
    mk=binascii.hexlify(hashlib.pbkdf2_hmac('sha1',password.encode(),salt,1000,32))
    k=AES.new(mk[:32],AES.MODE_ECB).encrypt(mk[:16]); k=k+k
    msg=AES.new(k,AES.MODE_CTR,counter=Counter.new(64,prefix=nonce,initial_value=0)).decrypt(body)
    ok=hmac.new(mk,msg,hashlib.sha1).hexdigest()==c_hmac
    return ok,msg
enc=open(sys.argv[1]).read()
for p in sys.argv[2:]:
    ok,m=decrypt(p,enc); print(p,ok); 
    if ok: print(m.decode('utf8','replace'))
