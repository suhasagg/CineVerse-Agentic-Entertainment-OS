"""Optional pgvector hybrid search. Embedding generation is caller-owned, not fabricated."""
import math
class HybridIndex:
    def __init__(self,dsn,dimension=512):
        if not isinstance(dimension,int) or not 1<=dimension<=3072:raise ValueError('Invalid dimension')
        self.dsn=dsn;self.dimension=dimension
        with self.connect() as db:
            db.execute('CREATE EXTENSION IF NOT EXISTS vector')
            db.execute(f'CREATE TABLE IF NOT EXISTS cv6_semantic (scope TEXT, key TEXT, content TEXT, embedding vector({dimension}), PRIMARY KEY(scope,key))')
    def connect(self):
        import psycopg
        from psycopg.rows import dict_row
        return psycopg.connect(self.dsn,row_factory=dict_row)
    def vector(self,embedding):
        if len(embedding)!=self.dimension or not all(math.isfinite(float(x)) for x in embedding):raise ValueError('Invalid vector')
        return '['+','.join(str(float(x)) for x in embedding)+']'
    def put(self,scope,key,content,embedding):
        with self.connect() as db:db.execute('INSERT INTO cv6_semantic VALUES (%s,%s,%s,%s::vector) ON CONFLICT(scope,key) DO UPDATE SET content=excluded.content,embedding=excluded.embedding',(scope,key,content,self.vector(embedding)))
    def search(self,scope,query,embedding,limit=8):
        with self.connect() as db:return db.execute("SELECT key,content,0.7*(1-(embedding <=> %s::vector))+0.3*ts_rank(to_tsvector('simple',content),plainto_tsquery('simple',%s)) AS score FROM cv6_semantic WHERE scope=%s ORDER BY score DESC LIMIT %s",(self.vector(embedding),query,scope,min(50,max(1,limit)))).fetchall()
    def forget(self,scope):
        with self.connect() as db:return db.execute('DELETE FROM cv6_semantic WHERE scope=%s',(scope,)).rowcount
