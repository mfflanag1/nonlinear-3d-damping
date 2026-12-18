"""Read-only comparison or extraction of the two independent ledgers."""
from pathlib import Path
from hashlib import sha256
import lzma
import sys

if __name__=='__main__':
    operation,root=sys.argv[1:]
    if operation not in ('compare','unpack'):
        raise ValueError(operation)
    for bits in ('160','224'):
        target=Path(root)/bits
        target.mkdir(parents=True,exist_ok=True)
        for key in (150,200):
            for stem in ('radial','slopes','summary'):
                name=f'{stem}{key}.txt'
                archive=Path('verify/ledger')/bits/name
                if stem!='summary':
                    body=lzma.decompress(archive.with_suffix('.txt.xz').read_bytes())
                else:
                    body=archive.read_bytes()
                path=target/name
                if operation=='unpack':
                    with path.open('xb') as f:
                        f.write(body)
                if path.read_bytes()!=body:
                    raise ArithmeticError((bits,name,'disagreement'))
                print(operation,bits,name,len(body),sha256(body).hexdigest())
