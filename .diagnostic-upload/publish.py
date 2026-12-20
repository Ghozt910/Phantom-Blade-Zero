"""Publish only issue-specific branch files. Never call the Releases API."""
from pathlib import Path
from hashlib import sha256,sha1
from urllib.request import Request,urlopen
import base64,gzip,json,os

REPO='Ghozt910/Phantom-Blade-Zero'
BRANCH='codex/fw960-diagnostic-r24'
assert os.environ['GITHUB_REPOSITORY']==REPO
assert os.environ['GITHUB_REF']=='refs/heads/'+BRANCH
commit=os.environ['GITHUB_SHA'];assert len(commit)==40
root=Path('.diagnostic-upload')
manifest=json.loads((root/'manifest.json').read_text())
assert manifest['repository']==REPO and manifest['branch']==BRANCH
assert manifest['destination']=='diagnostics/fw960-r24'
token=os.environ['GH_TOKEN'];api='https://api.github.com/repos/'+REPO
def call(path,method='GET',payload=None):
    assert path.startswith(('/git/','/commits/'))
    data=json.dumps(payload).encode() if payload is not None else None
    request=Request(api+path,data=data,method=method,headers={
        'Authorization':'Bearer '+token,'Accept':'application/vnd.github+json',
        'X-GitHub-Api-Version':'2022-11-28','User-Agent':'Ghozt910-PBZ-issue4-diagnostic',
        'Content-Type':'application/json'})
    with urlopen(request,timeout=120) as response:return json.load(response)
def blob(data):return sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
head=call('/git/ref/heads/'+BRANCH)
assert head['object']['sha']==commit,'Diagnostic branch moved; refusing to overwrite changes'
base_tree=call('/git/commits/'+commit)['tree']['sha']
elements=[];verified=[]
for asset in manifest['assets']:
    assert asset['name'] in ['PhantomBladeZero-v1.1.0-fw960-r24-test.elf','PhantomBladeZero-v1.1.0-fw960-r24-test-source-update.zip','SHA256SUMS.txt']
    transport=b''
    for part in asset['parts']:
        assert Path(part['path']).parent.as_posix()=='.diagnostic-upload/parts'
        data=Path(part['path']).read_bytes()
        assert len(data)==part['bytes'] and sha256(data).hexdigest()==part['sha256'] and blob(data)==part['gitBlobSha']
        transport+=data
    assert len(transport)==asset['transportBytes']
    data=gzip.decompress(transport) if asset['compression']=='gzip' else transport
    assert len(data)==asset['bytes'] and sha256(data).hexdigest()==asset['sha256']
    assert blob(data)==asset['gitBlobSha']
    created=call('/git/blobs','POST',{'encoding':'base64','content':base64.b64encode(data).decode()})
    assert created['sha']==asset['gitBlobSha']
    elements.append({'path':manifest['destination']+'/'+asset['name'],'mode':'100644','type':'blob','sha':created['sha']})
    verified.append({'name':asset['name'],'sha256':asset['sha256'],'bytes':len(data),'gitBlobSha':created['sha']})
for source,name in [('README.md','README.md'),('SOURCE-UPDATE.md','SOURCE-UPDATE.md')]:
    created=call('/git/blobs','POST',{'encoding':'utf-8','content':(root/source).read_text()})
    elements.append({'path':manifest['destination']+'/'+name,'mode':'100644','type':'blob','sha':created['sha']})
tree=call('/git/trees','POST',{'base_tree':base_tree,'tree':elements})
new=call('/git/commits','POST',{'message':'Share issue #4 firmware 9.60 diagnostic r24 without changing stable release','tree':tree['sha'],'parents':[commit]})
assert call('/git/ref/heads/'+BRANCH)['object']['sha']==commit
call('/git/refs/heads/'+BRANCH,'PATCH',{'sha':new['sha'],'force':False})
assert call('/git/ref/heads/'+BRANCH)['object']['sha']==new['sha']
print(json.dumps({'diagnosticCommit':new['sha'],'branch':BRANCH,'assets':verified,'releaseApiCalls':0,'mainChanged':False},indent=2))
