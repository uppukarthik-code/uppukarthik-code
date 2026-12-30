"""Download every file in the shared 'french colony/jpeg' Drive folder (read-only scope).
Writes to SOURCE_ROOT; skips files already present with the right size; verifies md5."""
import json, os, sys, hashlib, urllib.request, urllib.parse, concurrent.futures as cf
TOK = json.load(open(sys.argv[1]))['access_token']
FOLDER = sys.argv[3] if len(sys.argv) > 3 else '1DG0QZMWyQ_Ol2ZhPy7n2X6hRmcB-2_WR'  # jpeg/ by default; raw/ = 1QDRkDwNsn7Jk8naKEF39y6Lx3y_Y6eWj
ONLY = set(sys.argv[4].split(',')) if len(sys.argv) > 4 else None
DEST = sys.argv[2]; os.makedirs(DEST, exist_ok=True)
H = {'Authorization': 'Bearer ' + TOK}
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=120)
files, tok = [], None
while True:
    q = dict(q=f"'{FOLDER}' in parents and trashed=false", pageSize=1000,
             fields='nextPageToken,files(id,name,size,md5Checksum,mimeType)',
             supportsAllDrives='true', includeItemsFromAllDrives='true')
    if tok: q['pageToken'] = tok
    r = json.load(get('https://www.googleapis.com/drive/v3/files?' + urllib.parse.urlencode(q)))
    files += r['files']; tok = r.get('nextPageToken')
    if not tok: break
json.dump(files, open(os.path.join(DEST, '..', f'drive_listing_{os.path.basename(DEST)}.json'), 'w'), indent=1)
if ONLY: files = [f for f in files if f['name'] in ONLY]
print('listed', len(files), 'files,', sum(int(f.get('size', 0)) for f in files) / 1e9, 'GB', flush=True)
def dl(f):
    out = os.path.join(DEST, f['name'])
    if os.path.exists(out) and os.path.getsize(out) == int(f['size']):
        return f['name'], 'skip'
    for attempt in range(4):
        try:
            h = hashlib.md5(); tmp = out + '.part'
            with get(f"https://www.googleapis.com/drive/v3/files/{f['id']}?alt=media&supportsAllDrives=true") as r, open(tmp, 'wb') as o:
                while (b := r.read(1 << 20)):
                    o.write(b); h.update(b)
            if h.hexdigest() != f.get('md5Checksum', h.hexdigest()): raise IOError('md5 mismatch')
            os.replace(tmp, out); os.chmod(out, 0o444)
            return f['name'], 'ok'
        except Exception as e:
            err = e
    return f['name'], 'FAIL ' + str(err)
n = 0
with cf.ThreadPoolExecutor(12) as ex:
    for name, st in ex.map(dl, files):
        n += 1
        if st.startswith('FAIL') or n % 50 == 0: print(n, name, st, flush=True)
print('done', n)
