"""Audit the PUBLIC order-43 release ZIPs against GitHub asset digests.
Stream-hash the members and join the selected leaves to their notes, CNF,
LRAT, generator and import records. No external code is imported or run.
Pass the directory holding both ZIPs and SHA256SUMS as argv[1].
"""
import csv, hashlib, json, posixpath, re, sys
from collections import Counter
from pathlib import Path
from zipfile import ZipFile
here = Path(__file__).resolve().parent
if len(sys.argv) != 2: raise SystemExit("usage: python review-matrix.py ASSET_DIRECTORY")
assets = Path(sys.argv[1])
official = {x['asset']:x for x in json.loads((here/"official-release-assets.json").read_text(encoding="utf8")) if x["project"]==43}
if not __debug__: raise SystemExit('Run without -O')
def sha(stream):
    return hashlib.file_digest(stream,"sha256").hexdigest()
def at(root,k):
    return posixpath.normpath(root+k.replace("\\","/"))
counts = {}
for k,ref in official.items():
    path = assets/k
    with path.open("rb") as b:
        assert "sha256:"+sha(b)==ref["digest"] and path.stat().st_size==ref["bytes"]
    if k.endswith(".zip"):
        with ZipFile(path) as z:
            names = set(z.namelist())
            assert len(names)==len(z.infolist())
            manifest=json.loads(z.read("MEMBER-SHA256.json"))
            assert set(manifest)==names-{"MEMBER-SHA256.json"}
            for n,h in manifest.items():
                with z.open(n) as f: assert sha(f)==h,n
            counts[k]={"entries":len(names),"hashed_files":len(manifest)}
with ZipFile(assets/"p100-n43-prebalanced-evidence.zip") as z:
    prefix="20261129/extension-20261130/"
    full=json.loads(z.read("MEMBER-SHA256.json"))
    ledger=json.loads(z.read(prefix+"P100-PREBALANCED-291-HIGH-EVIDENCE.json"))
    edition=json.loads(z.read("PUBLIC-EDITION.json"))["original_and_public_note_digests"]
    assert all(full[p]==duo[1] for p,duo in edition.items())
    roles={"companion LRAT to independently exact clique census":"H1 PA24",
           "checkable alternative to explicit negative integral weights":"R1 rectangle",
           "cited computational subcase":"H7"}
    rows=[]
    sources=set()
    deps=set()
    for el in ledger['sat_leaves']:
        if el["role"] not in roles: continue
        uid,role,g=el["id"],roles[el["role"]],el["generator_ref"]
        src=ledger["generator_map"][g]
        hist=src["preferred_historical_source"]
        assert full[at(prefix,hist)]==g,uid
        sources.add(hist)
        pp=at(prefix,el["note"])
        assert pp in full
        for q in src["imports_current_unless_separately_pinned"]:
            ff=at(prefix,q["path"])
            assert full[ff]==q["sha256"],ff
            deps.add(ff)
        for kind in ["original_cnf","proof"]:
            v=el[kind]
            assert full[at(prefix,v["path"])]==v["sha256"],uid
        use = "independent alternative"
        if role=="H7":
            use = "short route" if not uid.startswith(("H7-00-two-one/","H7-00-singleton55/")) else "corroboration"
        rows.append([uid,role,use,pp,full[pp],at(prefix,hist),g]+[value for kind in ["original_cnf","proof"] for value in (at(prefix,el[kind]["path"]),el[kind]["sha256"])])
    assert len(set(r[0] for r in rows))==len(rows)==69
    assert {r[9] for r in rows}=={n for n in full if n.endswith(".lrat")}
    assert Counter(r[1] for r in rows)=={"H7":10,"H1 PA24":56,"R1 rectangle":3}
    assert sum(r[2]=="short route" for r in rows)==6
    dag=z.read(prefix+"P100-PREBALANCED-291-REVIEW-DAG.md").decode("utf-8-sig")
    # Diagnostic only. Abbreviated cross-references need a mathematical reading.
    plain = sorted(set(re.findall(r'`([a-zA-Z0-9-]+[.]txt)`',dag)))
    missing = [n for n in plain if at(prefix,n) not in full]
    limits="Comparison of public bytes and selected references. No solver or verifier rerun. No proof of coverage of the graph-to-CNF reductions."
    summary = dict(archives=counts, roles=Counter(r[1] for r in rows), selected_usage=Counter(r[2] for r in rows),
        public_notes_with_edition_map=len(edition), generators=len(sources), listed_import_paths=len(deps),
        explicit_txt_references=len(plain), missing_explicit_txt_references=missing, limits=limits)
    with (here/"n43-evidence.csv").open("w",encoding="utf-8-sig",newline="") as f:
        csv.writer(f, lineterminator="\n").writerows([["case","group","route","note","public_note_sha256","generator","generator_sha256","cnf","cnf_sha256","lrat","lrat_sha256"]]+rows)
    (here/"n43-review.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf8",newline="\n")
    print(json.dumps(summary,ensure_ascii=False))
