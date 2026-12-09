import argparse, csv, hashlib, json, zipfile, datetime, pathlib, statistics, math
ROOT=pathlib.Path(__file__).resolve().parent
GROUPS={'Financeiro':'ITUB4 BBAS3 BBDC4 SANB11 BPAC11 B3SA3','Petróleo e Gás':'PETR4 PRIO3','Materiais Básicos':'VALE3 GGBR4 SUZB3','Consumo':'MGLU3 LREN3 ALPA4 ABEV3 ASAI3','Industrial':'WEGE3 EMBJ3','Tecnologia':'TOTS3 LWSA3','Energia':'EGIE3 CMIG4 CPLE3','Saúde':'RDOR3 FLRY3 RADL3','Agronegócio':'SLCE3 AGRO3','Logística':'RAIL3 RENT3'}
CAT={t:s for s,ts in GROUPS.items() for t in ts.split()}
def extract(path):
 rows=[]; count=0; header=None; trailer=None; dates=set()
 with zipfile.ZipFile(path) as z:
  names=[n for n in z.namelist() if n.upper().endswith('.TXT')]; assert len(names)==1
  with z.open(names[0]) as f:
   for raw in f:
    line=raw.rstrip(b'\r\n');
    if line[:2]==b'00': header=line[23:31].decode(); continue
    if line[:2]==b'99': trailer=line; continue
    assert line[:2]==b'01'; count+=1
    if line[24:27]!=b'010': continue
    if len(line)!=245: line=line.decode('utf-8').encode('latin-1'); assert len(line)==245
    dates.add(line[2:10].decode()); t=line[12:24].strip().decode()
    if t not in CAT: continue
    d=datetime.datetime.strptime(line[2:10].decode(),'%Y%m%d').date().isoformat()
    factor=int(line[210:217]); assert factor==1
    assert line[52:56].strip()==b'R$'
    o,h,l,c=[int(line[a:b])/100 for a,b in [(56,69),(69,82),(82,95),(108,121)]]
    q=int(line[152:170]); v=int(line[170:188])/100
    assert 0<l<=min(o,c)<=max(o,c)<=h and q>0 and v>0
    rows.append([t,d,o,h,l,c,q,v])
 assert header and trailer and int(trailer[31:42]) in (count,count+2),(count,trailer)
 assert rows and len({(r[0],r[1]) for r in rows})==len(rows)
 rows.sort(key=lambda r:(r[0],r[1])); return rows,dict(arquivo=path.name,sha256=hashlib.file_digest(open(path,'rb'),'sha256').hexdigest(),registros_fonte=count,data_arquivo=header,pregoes_fonte=len(dates),trailer_declarado=int(trailer[31:42]),total_com_header_trailer=count+2,trailer_conforme_layout=int(trailer[31:42])==count+2)
def main():
 p=argparse.ArgumentParser(); p.add_argument('zip',nargs='+',type=pathlib.Path); a=p.parse_args(); rows=[]; sources=[]
 for path in a.zip:
  r,m=extract(path); rows+=r;sources.append(m)
 unique={}
 for r in rows:
  k=tuple(r[:2]); assert k not in unique or unique[k]==r, f'Conflito {k}';unique[k]=r
 rows=sorted(unique.values()); data=dict(schema=1,origem='COTAHIST B3 — preços não ajustados',catalogo=CAT,fontes=sources,rows=rows)
 payload=json.dumps(data,ensure_ascii=False,separators=(',',':')); (ROOT/'dashboard_data.json').write_text(payload,encoding='utf-8'); template=(ROOT/'template.html').read_text(); (ROOT/'index.local.html').write_text(template.replace('__DATA__',payload.replace('<','\\u003c')),encoding='utf-8'); print(len(rows),len({r[0] for r in rows}),min(r[1] for r in rows),max(r[1] for r in rows)); print(sources)
if __name__=='__main__':
 if not __debug__: raise RuntimeError('Execute sem -O: validações obrigatórias')
 main()
