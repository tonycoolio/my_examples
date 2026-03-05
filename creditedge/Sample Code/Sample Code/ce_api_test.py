import time
import hashlib
import hmac
import base64
import requests
import datetime

import os


os.environ["http_proxy"] = "http://zs-gip-ldn.gam.com:9480"
os.environ["https_proxy"] = "http://zs-gip-ldn.gam.com:9480"


def genCERequestHeader(publicKey, privateKey,host):
    utcTimeNow = datetime.datetime.utcnow()
    timeFormatted = time.strftime('%a, %d %b %Y %H:%M:%S GMT', utcTimeNow.timetuple())
    unixtime = int((utcTimeNow - datetime.datetime(1970,1,1)).total_seconds())
    publicKey = publicKey
    privateKey =privateKey
    host = host
 
    # Create signature
    message = str(unixtime) + publicKey
    digest = hmac.new(bytes(privateKey, 'utf-8'), bytes(message, 'utf-8'), hashlib.sha256).digest()
    signature = (base64.b64encode(digest)).decode('utf-8') 
    #if __DEBUG__:
    #    app.logger.debug('=========== Signature: ' + signature)
    return { 'Accept': 'application/json',
            'Date': timeFormatted,
            'X-ApiAuth-PublicKey': publicKey,
            'X-ApiAuth-Signature': signature,
            'Host': host,
            'Connection': 'Keep-Alive' }
# set X-ApiAuth-PublicKey header
PUBLIC = 'ZZZZZZZ-ZZZZ-ZZZZ-ZZZZ-ZZZZZZZZZZZZ'; # Replace with your API Public Key
PRIVATE = 'ZZZZZZZ-ZZZZ-ZZZZ-ZZZZ-ZZZZZZZZZZZZ';# Replace with your API Private Key
HOST = 'api.creditedge.com';

HEADERS = genCERequestHeader(PUBLIC,PRIVATE,HOST)
r = requests.get(url='https://'+HOST+'/v1/entities/summary/037833',headers = HEADERS)
print(r.content)