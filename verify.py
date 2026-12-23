"""Verify the Daystar TV trial using only Python 3 and OpenSSL 3. No extraction."""
import hashlib
import json
import subprocess
import sys
import time
import zipfile
from pathlib import Path

KEY = 'd06ccfa87878af4aa3cf9e5451786781ffbf3acf8cc5fbe09779da334a0f5d9c'
IMAGE = '36ca4f326dda86d0ea58ee4c8434fcbf0a0f5462d81232accc7436b66a2460d2'
PNG = '1_0_1_30D_C94_3_EB0000_0_0_0.png'
ZIP = 'SatSync-Daystar-TV-test-v1.zip'


def check(ok, field):
    if not ok:
        raise ValueError('Rejected: '+field)


def sha(content):
    return hashlib.sha256(content).hexdigest()


def verify(root):
    names = {PNG, ZIP, 'manifest.json', 'manifest.sig', 'daystar-test.pem'}
    check({p.name for p in root.iterdir()}==names,'files')
    for f in root.iterdir():
        check(f.is_file() and not f.is_symlink() and f.stat().st_size<=20000,'file type or size')
    key = root/'daystar-test.pem'
    check(sha(key.read_bytes())==KEY,'trust anchor')
    signature = root/'manifest.sig'
    check(signature.stat().st_size==64,'signature length')
    manifest = root/'manifest.json'
    subprocess.run(['openssl','pkeyutl','-verify','-pubin','-inkey',str(key),
                    '-rawin','-in',str(manifest),'-sigfile',str(signature)],check=True)
    data = manifest.read_bytes()
    obj = json.loads(data)
    expected = dict(schema=1,channel='test',deployable=False,tag='daystar-test-v1',sequence=1,
                    station='Daystar TV',ref='1:0:1:30D:C94:3:EB0000:0:0:0',width=220,height=132,
                    key_sha256=KEY,signature='Ed25519',issued_utc=obj['issued_utc'],
                    expires_utc=obj['issued_utc']+2592000,files={})
    check(type(obj['issued_utc']) is int and obj['issued_utc']-300 <= time.time() < expected['expires_utc'],'time')
    for name in (PNG, ZIP):
        value = (root/name).read_bytes()
        expected['files'][name] = dict(size=len(value),sha256=sha(value))
    check((json.dumps(expected,sort_keys=True,separators=(',',':'))+'\n').encode()==data,'manifest')
    raw = (root/PNG).read_bytes()
    check(len(raw)==11859 and sha(raw)==IMAGE,'Daystar TV')
    check(raw.startswith(b'\x89PNG\r\n\x1a\n') and raw[16:24]==bytes.fromhex('000000dc00000084'),'dimensions')
    with zipfile.ZipFile(root/ZIP) as archive:
        check(archive.namelist()==['picon/'+PNG] and not archive.comment,'paths')
        info=archive.infolist()[0]
        check(info.file_size==len(raw) and info.compress_type==zipfile.ZIP_STORED and
              info.external_attr >> 16 == 0o100644 and not info.extra,'ZIP header')
        check(archive.read(info)==raw,'PNG in ZIP')
    print('Daystar TV: signed test verified, installation disabled.')


if __name__=='__main__':
    verify(Path(sys.argv[1] if len(sys.argv)>1 else 'trial'))
