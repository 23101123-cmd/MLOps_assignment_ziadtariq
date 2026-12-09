import io,zipfile,urllib.request,pathlib
URL='https://archive.ics.uci.edu/static/public/601/ai4i+2020+predictive+maintenance+dataset.zip'
if __name__=='__main__':
    p=pathlib.Path('data/raw.csv'); p.parent.mkdir(exist_ok=True)
    with urllib.request.urlopen(URL,timeout=60) as r: z=zipfile.ZipFile(io.BytesIO(r.read()))
    p.write_bytes(z.read('ai4i2020.csv')); print(p,p.stat().st_size)
