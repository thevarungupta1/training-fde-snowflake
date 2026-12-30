import os, json, time, re
from pathlib import Path
import psycopg
from psycopg.rows import dict_row
from google.genai import types

def connect():
    return psycopg.connect(host="127.0.0.1",port=55432,dbname="facilities",user="learner",
        password=os.environ["LAB_PASSWORD"],row_factory=dict_row,autocommit=True)

def embed(client,text):
    r=client.models.embed_content(model="gemini-embedding-2",contents=text,
        config=types.EmbedContentConfig(output_dimensionality=768))
    values=r.embeddings[0].values
    assert len(values)==768
    return json.dumps(values)

def split(records):
    for page in records:
        text=page["text"]
        for method,parts in [("section",[text]),("fixed",[text[i:i+120] for i in range(0,len(text),100)])]:
            for i,body in enumerate(parts):
                yield dict(page,id=f"{page['doc']}-P{page['p']}-{method}-{i}",strategy=method,body=body)

def ingest(conn,client,chunks):
    conn.execute(Path("schema.sql").read_text())
    for c in chunks:
        if conn.execute("SELECT id FROM lab26_chunks WHERE id=%s AND body=%s",(c["id"],c["body"])).fetchone():
            continue
        vector=embed(client,f"title: {c['doc']} {c['asset']} | text: {c['body']}")
        conn.execute('''INSERT INTO lab26_chunks(id,doc,building,asset,page,strategy,body,embedding)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s::vector)
            ON CONFLICT(id) DO UPDATE SET body=excluded.body,embedding=excluded.embedding,
            building=excluded.building,asset=excluded.asset''',
            (c["id"],c["doc"],c["b"],c["asset"],c["p"],c["strategy"],c["body"],vector))

def semantic(conn,v,b=None,k=5,strategy="section"):
    return conn.execute('''SELECT id,building,asset,body,1-(embedding <=> %s::vector) AS score
        FROM lab26_chunks WHERE strategy=%s AND (%s::text IS NULL OR building=%s)
        ORDER BY embedding <=> %s::vector LIMIT %s''',(v,strategy,b,b,v,k)).fetchall()

def lexical(conn,term,b):
    return conn.execute('''SELECT id,building,asset,body FROM lab26_chunks,
        plainto_tsquery('simple',%s) AS q WHERE building=%s AND strategy='section'
        AND search @@ q ORDER BY ts_rank(search,q) DESC,id LIMIT 10''',(term,b)).fetchall()

def hybrid(conn,v,q,b):
    asset=re.search(r'[A-Z]+(?:-[A-Z0-9]+)+',q)
    term=asset.group() if asset else q
    exact=conn.execute("SELECT id,building,asset,body FROM lab26_chunks WHERE building=%s AND strategy='section' AND asset=%s ORDER BY id",(b,term)).fetchall()
    lists=[semantic(conn,v,b,10),lexical(conn,term,b),exact]
    scores,rows={},{}
    for hits in lists:
        for rank,row in enumerate(hits,1):
            key=row["id"]
            rows[key]=row
            scores[key]=scores.get(key,0)+1/(60+rank)
    return [dict(rows[key],rrf=scores[key]) for key in sorted(rows,key=scores.get,reverse=True)]

def rerank(rows,q):
    terms=set(re.findall(r"[a-z0-9]+",q.lower()))-{"the","is","for","what","in","of","a"}
    def score(row):
        match=int(row["asset"] in q)
        overlap=len(terms.intersection(re.findall(r"[a-z0-9]+",row["body"].lower())))
        return match,overlap,row["rrf"]
    return sorted(rows,key=score,reverse=True)
