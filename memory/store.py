"""Six-layer persistence. SQLite for local trusted workspace, optional Postgres."""
import sqlite3,json,time,re,os
from pathlib import Path
from contextlib import contextmanager
LAYERS=('working','episodic','semantic','procedural','personalization','reflective')
class Memory:
    def __init__(self,path,dsn=None):
        self.path=Path(path);self.path.parent.mkdir(parents=True,exist_ok=True);self.dsn=dsn or os.getenv('CINEVERSE_POSTGRES_DSN')
        with self.connect() as db:
            db.execute('CREATE TABLE IF NOT EXISTS cv6_memory (scope TEXT, layer TEXT, key TEXT, value TEXT, provenance TEXT, updated DOUBLE PRECISION, PRIMARY KEY(scope,layer,key))')
    @contextmanager
    def connect(self):
        if self.dsn:
            import psycopg
            from psycopg.rows import dict_row
            with psycopg.connect(self.dsn,row_factory=dict_row) as db:yield db
            return
        db=sqlite3.connect(self.path,timeout=15);db.row_factory=sqlite3.Row
        try:
            with db:yield db
        finally:db.close()
    def sql(self,s):return s.replace('?','%s') if self.dsn else s
    def validate(self,scope,layer=None):
        if not re.fullmatch(r'[a-f0-9]{16}',scope) or (layer is not None and layer not in LAYERS):raise ValueError('Invalid memory scope or layer')
    def put(self,scope,layer,key,value,source):
        self.validate(scope,layer);raw=json.dumps(value,ensure_ascii=False)
        if len(raw)>120000:raise ValueError('Memory value too large')
        with self.connect() as db:db.execute(self.sql('INSERT INTO cv6_memory VALUES (?,?,?,?,?,?) ON CONFLICT(scope,layer,key) DO UPDATE SET value=excluded.value,provenance=excluded.provenance,updated=excluded.updated'),(scope,layer,key,raw,source,time.time()))
    def get(self,scope,layer=None,limit=30):
        self.validate(scope,layer)
        with self.connect() as db:
            q='SELECT * FROM cv6_memory WHERE scope=?';params=[scope]
            if layer:q+=' AND layer=?';params.append(layer)
            q+=' ORDER BY updated DESC LIMIT ?';params.append(max(1,min(100,limit)))
            return [{**dict(r),'value':json.loads(r['value'])} for r in db.execute(self.sql(q),params).fetchall()]
    def context(self,scope,budget=5000,query=''):
        out=[];tokens=set(re.findall(r'\w+',query.lower()))
        for layer in ('semantic','procedural','episodic','reflective','personalization','working'):
            rows=self.get(scope,layer,20)
            if query and layer=='semantic':rows.sort(key=lambda r:len(tokens & set(re.findall(r'\w+',json.dumps(r['value']).lower()))),reverse=True)
            for r in rows[:3]:
                size=len(json.dumps(r))
                if size<=budget:out.append(r);budget-=size
        return out
    def forget(self,scope,layer):
        self.validate(scope,layer)
        with self.connect() as db:return db.execute(self.sql('DELETE FROM cv6_memory WHERE scope=? AND layer=?'),(scope,layer)).rowcount
