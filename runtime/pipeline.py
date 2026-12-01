"""Offline SQLite reference for six-role handoffs. Never sends or calls a model."""
import argparse
import json
import sqlite3
import tempfile
from pathlib import Path

ROLES=("search","analitic","design","sdr","closer","sr")

class Pipeline:
    def __init__(self, path):
        self.db=sqlite3.connect(path)
        self.db.row_factory=sqlite3.Row
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS leads(id TEXT PRIMARY KEY, owner TEXT NOT NULL DEFAULT 'sdr',
          opted_out INTEGER NOT NULL DEFAULT 0);
        CREATE TABLE IF NOT EXISTS outputs(lead TEXT NOT NULL REFERENCES leads(id),
          role TEXT NOT NULL, revision INTEGER NOT NULL, payload TEXT NOT NULL,
          PRIMARY KEY(lead,role));
        CREATE TABLE IF NOT EXISTS approvals(lead TEXT NOT NULL REFERENCES leads(id),
          role TEXT NOT NULL, revision INTEGER NOT NULL, PRIMARY KEY(lead,role));
        """)
    def close(self):
        self.db.close()
    def add_lead(self, lead):
        with self.db:
            self.db.execute("INSERT OR IGNORE INTO leads(id) VALUES(?)",(lead,))
    def output(self, lead, role):
        row=self.db.execute("SELECT revision,payload FROM outputs WHERE lead=? AND role=?",(lead,role)).fetchone()
        return (row["revision"],json.loads(row["payload"])) if row else None
    def ready(self, lead, role):
        state=self.db.execute("SELECT * FROM leads WHERE id=?",(lead,)).fetchone()
        if not state or state["opted_out"] or role not in ROLES:
            return False
        if role=="search":
            return True
        if role=="analitic":
            return self.output(lead,"search") is not None
        if role in ("design","sdr"):
            return self.output(lead,"analitic") is not None and (role!="sdr" or state["owner"]=="sdr")
        if role=="closer":
            demo=self.output(lead,"design")
            qualified=self.output(lead,"sdr")
            approved=self.db.execute("SELECT revision FROM approvals WHERE lead=? AND role='design'",(lead,)).fetchone()
            return bool(demo and qualified and qualified[1].get("interest_confirmed") is True and approved and approved["revision"]==demo[0] and state["owner"]=="closer")
        return True
    def record(self, lead, role, payload):
        if not self.ready(lead,role):
            raise ValueError("handoff blocked")
        if not isinstance(payload,dict):
            raise ValueError("object required")
        previous=self.output(lead,role)
        if previous and previous[1]==payload:
            return previous[0]
        revision=(previous[0]+1) if previous else 1
        with self.db:
            self.db.execute("INSERT INTO outputs VALUES(?,?,?,?) ON CONFLICT(lead,role) DO UPDATE SET revision=excluded.revision,payload=excluded.payload",(lead,role,revision,json.dumps(payload,sort_keys=True)))
            self.db.execute("DELETE FROM approvals WHERE lead=? AND role=?",(lead,role))
        return revision
    def approve_demo(self, lead, revision, *, verified_admin=False):
        current=self.output(lead,"design")
        if not verified_admin or not current or current[0]!=revision:
            raise ValueError("approval rejected")
        with self.db:
            self.db.execute("INSERT OR REPLACE INTO approvals VALUES(?,?,?)",(lead,"design",revision))
    def transfer_to_closer(self,lead):
        q=self.output(lead,"sdr")
        if not q or q[1].get("interest_confirmed") is not True:
            raise ValueError("lead not qualified")
        with self.db:
            cur=self.db.execute("UPDATE leads SET owner='closer' WHERE id=? AND owner='sdr' AND opted_out=0",(lead,))
            if cur.rowcount!=1:
                raise ValueError("transfer blocked")
    def opt_out(self,lead):
        with self.db:
            self.db.execute("UPDATE leads SET opted_out=1 WHERE id=?",(lead,))

def demo():
    with tempfile.TemporaryDirectory() as folder:
        p=Pipeline(Path(folder)/"demo.sqlite")
        p.add_lead("SYNTHETIC")
        p.record("SYNTHETIC","search",{"company":"Empresa ficticia"})
        p.record("SYNTHETIC","analitic",{"hypothesis":"cardapio digital"})
        rev=p.record("SYNTHETIC","design",{"asset":"mock-only"})
        p.record("SYNTHETIC","sdr",{"interest_confirmed":True})
        p.approve_demo("SYNTHETIC",rev,verified_admin=True)
        p.transfer_to_closer("SYNTHETIC")
        p.record("SYNTHETIC","closer",{"proposal":"simulated"})
        p.record("SYNTHETIC","sr",{"status":"review"})
        print(json.dumps({"mode":"dry_run","roles":ROLES,"external_sends":0}))
        p.close()
if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--demo",action="store_true")
    if parser.parse_args().demo:
        demo()
