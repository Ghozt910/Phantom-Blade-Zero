"""One-release publisher run by the repository's own GitHub Actions token."""
from pathlib import Path
from hashlib import sha256
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from urllib.parse import quote,urlparse
import json,os
REPO='Ghozt910/Phantom-Blade-Zero'
assert os.environ['GITHUB_REPOSITORY']==REPO
assert os.environ['GITHUB_REF']=='refs/heads/codex/publish-pbz-v1.1.0'
token=os.environ['GH_TOKEN'];base=Path('.release-upload')
manifest=json.loads((base/'manifest.json').read_text())
assert manifest['tag']=='v1.1.0' and manifest['repository']==REPO
assert len(manifest['targetCommit'])==40
api='https://api.github.com/repos/'+REPO
def call(url,method='GET',payload=None,content_type='application/json'):
 host=urlparse(url).hostname
 assert host in ['api.github.com','uploads.github.com']
 if isinstance(payload,dict):payload=json.dumps(payload).encode()
 request=Request(url,data=payload,method=method,headers={
  'Authorization':'Bearer '+token,'Accept':'application/vnd.github+json',
  'X-GitHub-Api-Version':'2022-11-28','User-Agent':'Ghozt910-PBZ-release','Content-Type':content_type})
 with urlopen(request,timeout=120) as response:return json.load(response)
assets=[]
for asset in manifest['assets']:
 name=asset['name'];assert Path(name).name==name
 data=b''
 for part in asset['parts']:
  assert Path(part['path']).parent.as_posix()=='.release-upload/parts'
  chunk=Path(part['path']).read_bytes()
  assert len(chunk)==part['bytes'] and sha256(chunk).hexdigest()==part['sha256']
  data+=chunk
 assert len(data)==asset['bytes'] and sha256(data).hexdigest()==asset['sha256'],name
 assets.append((asset,data))
body=(base/'RELEASE-NOTES.md').read_text()
assert 'Known bug: slow game-feature initialization' in body
assert '## Support' in body and body.index('## Support')<body.index('## Download')
try:release=call(api+'/releases/tags/v1.1.0')
except HTTPError as error:
 if error.code!=404:raise
 release=call(api+'/releases','POST',{
  'tag_name':'v1.1.0','target_commitish':manifest['targetCommit'],
  'name':'Phantom Blade Zero v1.1.0 — Compatibility Update',
  'body':body,'draft':True,'prerelease':False})
assert release['tag_name']=='v1.1.0'
present={item['name']:item for item in call(release['assets_url'])}
verified=[]
for asset,data in assets:
 expected='sha256:'+asset['sha256']
 if asset['name'] in present:
  item=present[asset['name']]
  assert item['size']==asset['bytes'] and item.get('digest')==expected,'An existing release asset differs; refusing to overwrite it'
 else:
  upload=release['upload_url'].split('{')[0]+'?name='+quote(asset['name'])
  item=call(upload,'POST',data,asset['contentType'])
  assert item['state']=='uploaded' and item['size']==asset['bytes'] and item.get('digest')==expected,item.get('name')
 verified.append({'name':item['name'],'sha256':asset['sha256'],'bytes':item['size'],'url':item['browser_download_url']})
release=call(release['url'],'PATCH',{
 'name':'Phantom Blade Zero v1.1.0 — Compatibility Update','body':body,
 'draft':False,'prerelease':False,'make_latest':'true'})
assert not release['draft']
# Preserve the original release and its downloads; point affected users to the fix.
old=call(api+'/releases/tags/v1.0.0')
banner='> **Compatibility update available:** [Phantom Blade Zero v1.1.0](https://github.com/'+REPO+'/releases/tag/v1.1.0) fixes startup/controller handling. See its tested-firmware scope and known slow-startup bug before downloading.\n\n'
if 'Compatibility update available:' not in (old.get('body') or ''):
 call(old['url'],'PATCH',{'body':banner+(old.get('body') or '')})
print(json.dumps({'published':True,'release':release['html_url'],'assets':verified,'oldReleasePreserved':True},indent=2))
