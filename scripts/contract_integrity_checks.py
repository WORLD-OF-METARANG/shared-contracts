#!/usr/bin/env python3
"""Pure Python 3.12 stdlib contract integrity checks (i18n, OpenAPI 3.1 & Proto3)."""
from __future__ import annotations
import glob, hashlib, json, os, re

HTTP_VERBS = {"get", "put", "post", "delete", "options", "head", "patch", "trace"}
PATH_META = {"parameters", "summary", "description", "servers", "$ref"}
HEX64_RE = re.compile(r"^[0-9a-f]{64}$")
LEX_RE = re.compile(r'"(?:\\.|[^"\\])*"|//[^\n]*|/\*[\s\S]*?\*/')
STMT_RE = re.compile(
    r"^(?:syntax\s*=\s*\"S\"|package\s+[A-Za-z_][\w.]*|import\s+(?:public\s+|weak\s+)?\"S\"|option\s+[\w.()]+\s*=\s*.+|reserved\s+.+"
    r"|rpc\s+[A-Za-z_]\w*\s*\(\s*(?:stream\s+)?[A-Za-z_.][\w.]*\s*\)\s*returns\s*\(\s*(?:stream\s+)?[A-Za-z_.][\w.]*\s*\)"
    r"|(?:repeated\s+|optional\s+)?(?:map\s*<[^<>]+>|[A-Za-z_.][\w.]*)\s+[A-Za-z_]\w*\s*=\s*-?\d+(?:\s*\[.*\])?|[A-Za-z_]\w*\s*=\s*-?\d+(?:\s*\[.*\])?)$",
    re.DOTALL,
)
HEAD_RE = re.compile(r"^(?:service|message|enum|oneof|extend)\s+[A-Za-z_][\w.]*$|^rpc\s+[A-Za-z_]\w*\s*\(.*\)\s*returns\s*\(.*\)$|^option\s+[\w.()]+\s*=$", re.DOTALL)


def compact_sha256(obj) -> str:
    return hashlib.sha256(json.dumps(obj, separators=(",", ":"), ensure_ascii=False).encode("utf-8")).hexdigest()


def validate_i18n_digests(root: str, man: dict, lock: dict) -> list[str]:
    errs, locales, kcnt, lmap = [], man.get("locales", []), man.get("key_count_per_locale"), (lock.get("i18n_locale_digests") or {})
    for loc in locales:
        code, sha, rel = str(loc.get("code", "")), str(loc.get("sha256", "")), str(loc.get("file", ""))
        if not HEX64_RE.match(sha) or loc.get("keyCount") != kcnt or (code in lmap and lmap[code] != sha):
            errs.append(f"i18n locale digest/keyCount mismatch on '{code}'")
        for cand in (os.path.join(root, rel), os.path.join(root, "i18n", rel)):
            if rel and os.path.isfile(cand):
                doc = json.loads(open(cand, encoding="utf-8").read())
                if not isinstance(doc, dict) or len(doc) != kcnt or compact_sha256(doc) != sha:
                    errs.append(f"i18n dictionary file SHA-256 mismatch on '{rel}'")
    exp = hashlib.sha256("|".join(f"{x.get('code')}:{x.get('sha256')}" for x in locales).encode("utf-8")).hexdigest()
    if man.get("bundle_sha256") != exp or (lock.get("i18n_bundle_sha256") and exp != lock["i18n_bundle_sha256"]):
        errs.append("i18n/locales-manifest.json:bundle_sha256 mismatch")
    return errs


def validate_openapi_registry(root: str) -> list[str]:
    reg_fp = os.path.join(root, "openapi", "registry-openapi-3.1.json")
    if not os.path.isfile(reg_fp):
        return ["Missing openapi/registry-openapi-3.1.json"]
    reg = json.loads(open(reg_fp, encoding="utf-8").read())
    errs = [] if re.match(r"^3\.1\.\d+$", str(reg.get("openapi_target_standard", ""))) else ["Invalid openapi_target_standard"]
    specs, real_root = reg.get("specifications"), os.path.realpath(root)
    if not isinstance(specs, list) or not specs or len(specs) != reg.get("total_specs"):
        return errs + ["openapi specifications count mismatch"]
    for sp in specs:
        cpath = str(sp.get("canonical_path") or "")
        fp = os.path.realpath(os.path.join(root, cpath))
        if not fp.startswith(real_root + os.sep) or not os.path.isfile(fp):
            errs.append(f"Missing OpenAPI spec: {cpath}"); continue
        raw = open(fp, encoding="utf-8").read()
        if sp.get("format") == "json":
            try: doc = json.loads(raw)
            except Exception as exc: errs.append(f"{cpath}: invalid JSON ({exc})"); continue
            if not isinstance(doc, dict) or not doc: errs.append(f"{cpath}: empty OpenAPI JSON")
            elif "openapi" in doc or cpath.endswith(".openapi.json"):
                info, paths, comps = doc.get("info"), doc.get("paths"), doc.get("components")
                if not re.match(r"^3\.(?:0|1)\.\d+$", str(doc.get("openapi", ""))) or not isinstance(info, dict) or not info.get("title") or not info.get("version"):
                    errs.append(f"{cpath}: invalid openapi version or info")
                if not (isinstance(paths, dict) and paths) and not (isinstance(comps, dict) and comps): errs.append(f"{cpath}: empty paths and components")
                for pk, pv in (paths or {}).items() if isinstance(paths, dict) else []:
                    if not str(pk).startswith("/") or not isinstance(pv, dict) or not any(k.lower() in HTTP_VERBS and isinstance(v, dict) for k, v in pv.items()) or any(k.lower() not in (HTTP_VERBS | PATH_META) and not k.startswith("x-") for k in pv):
                        errs.append(f"{cpath}: invalid path '{pk}'")
            elif any(not re.match(r"^(?:GET|PUT|POST|DELETE|OPTIONS|HEAD|PATCH|TRACE)\s+/\S*$", str(k)) or not isinstance(v, dict) or not v for k, v in doc.items()):
                errs.append(f"{cpath}: invalid operation map")
        else:
            mp = re.search(r"^paths:\s*\n((?:[ ]+.*\n|\s*\n)*)", raw, re.MULTILINE)
            pbody = mp.group(1) if mp else ""
            routes = re.findall(r"^([ ]+)(/\S*):\s*$", pbody, re.MULTILINE)
            if any(l.startswith("\t") for l in raw.splitlines()) or not re.search(r"^openapi:\s*['\"]?3\.(?:0|1)\.\d+['\"]?\s*$", raw, re.MULTILINE) or not re.search(r"^info:\s*\n(?:[ ]+.+\n)*?[ ]+title:\s*\S+", raw, re.MULTILINE) or not re.search(r"^info:\s*\n(?:[ ]+.+\n)*?[ ]+version:\s*\S+", raw, re.MULTILINE) or (not routes and not re.search(r"^components:\s*\n[ ]+\S+", raw, re.MULTILINE)) or (mp and not routes and pbody.strip() not in ("", "{}")):
                errs.append(f"{cpath}: invalid OpenAPI YAML structure")
            r_ind, cur_rt, c_ind = (len(routes[0][0]) if routes else 0), None, None
            for ln in pbody.splitlines():
                if ln.strip() and not ln.lstrip().startswith("#") and (mk := re.match(r"^([ ]+)([^\s:]+):", ln)):
                    ind, k = len(mk.group(1)), mk.group(2).strip("'\"")
                    if ind == r_ind and k.startswith("/"): cur_rt, c_ind = k, None
                    elif cur_rt and ind > r_ind and (c_ind is None or ind == c_ind):
                        c_ind = ind
                        if k.lower() not in (HTTP_VERBS | PATH_META) and not k.startswith("x-"): errs.append(f"{cpath}: invalid HTTP verb '{k}'")
    return errs


def validate_protos_and_lock(root: str, lock: dict) -> list[str]:
    proto_files = sorted(glob.glob(os.path.join(root, "proto", "**", "*.proto"), recursive=True))
    locked_p, found = lock.get("protos", {}), {os.path.relpath(p, root).replace("\\", "/") for p in proto_files}
    errs = [f"Unlocked .proto: {x}" for x in sorted(found - set(locked_p))] + [f"BREAKING CHANGE: removed proto {x}" for x in sorted(set(locked_p) - found)]
    for pf in proto_files:
        rel, raw = os.path.relpath(pf, root).replace("\\", "/"), open(pf, encoding="utf-8-sig").read()
        clean_raw = LEX_RE.sub(lambda m: m.group(0) if m.group(0).startswith('"') else "", raw)
        if "/*" in LEX_RE.sub(lambda m: '"S"' if m.group(0).startswith('"') else "", raw): errs.append(f"{rel}: unclosed comment"); continue
        if not re.search(r'^\s*syntax\s*=\s*"proto3"\s*;', clean_raw, re.MULTILINE) or not re.search(r"^\s*package\s+[A-Za-z_][\w.]*\s*;", clean_raw, re.MULTILINE): errs.append(f"{rel}: missing proto3 syntax or package")
        clean = LEX_RE.sub(lambda m: '"S"' if m.group(0).startswith('"') else "", raw)
        buf, depth, opt_b = [], 0, 0
        for ch in clean:
            if ch not in "{};": buf.append(ch); continue
            tok = "".join(buf).strip(); buf.clear()
            if ch == "{":
                depth += 1
                if opt_b or tok.startswith("option "): opt_b += 1
                elif not HEAD_RE.match(tok): errs.append(f"{rel}: bad header '{tok[:30]}'")
            elif ch == "}":
                depth -= 1; opt_b = max(0, opt_b - 1) if opt_b else (errs.append(f"{rel}: missing ';'") or 0 if tok else 0)
            elif tok and not opt_b and not STMT_RE.match(tok): errs.append(f"{rel}: bad statement '{tok[:40]}'")
            if depth < 0: errs.append(f"{rel}: unbalanced '}}'")
        if depth != 0 or "".join(buf).strip(): errs.append(f"{rel}: unbalanced braces or trailing tokens")
        bases = (root, os.path.join(root, "proto"), os.path.dirname(pf), os.path.join(root, "proto/world3d"), os.path.join(root, "proto/world3d/protos"), os.path.join(root, "proto/core"))
        for imp in re.findall(r'\bimport\s+(?:public\s+|weak\s+)?"([^"]+)"\s*;', clean_raw):
            if not imp.startswith("google/protobuf/") and not any(os.path.isfile(os.path.join(b, imp)) for b in bases): errs.append(f"{rel}: unresolved import '{imp}'")
        svcs = {m.group(1): set(re.findall(r"\brpc\s+([A-Za-z_]\w*)\s*\(", m.group(2))) for m in re.finditer(r"\bservice\s+([A-Za-z_]\w*)\s*\{([^{}]*)\}", clean)}
        errs.extend(f"BREAKING CHANGE in {rel}: removed service {ms}" for ms in sorted(set(locked_p.get(rel, [])) - set(svcs)))
        errs.extend(f"BREAKING CHANGE in {rel}:{sn}: removed RPCs {sorted(set(lrs) - svcs[sn])}" for sn, lrs in (lock.get("proto_rpcs", {}).get(rel) or {}).items() if sn in svcs and (set(lrs) - svcs[sn]))
        bs, ms, mf, mt, mr = [], [], {}, {}, {}
        for ln in (x.strip() for x in clean.replace("{", "{\n").replace("}", "\n}\n").splitlines() if x.strip()):
            if md := re.match(r"^(message|enum|service|oneof)\s+([A-Za-z_]\w*)\s*\{$", ln):
                bs.append(md.group(1))
                if md.group(1) == "message": ms.append(md.group(2)); fn = ".".join(ms); mf.setdefault(fn, {}); mt.setdefault(fn, set()); mr.setdefault(fn, set())
            elif ln == "}": (ms.pop() if bs and bs.pop() == "message" and ms else None)
            elif ln.endswith("{"): bs.append("anon")
            elif bs and bs[-1] in ("message", "oneof") and ms:
                fn = ".".join(ms)
                if ln.startswith("reserved ") and '"S"' not in ln:
                    for p in ln[9:].rstrip(";").split(","):
                        if m := re.match(r"^\s*(\d+)\s+to\s+(max|\d+)\s*$", p): mr[fn].add((int(m.group(1)), 536870911 if m.group(2) == "max" else int(m.group(2))))
                        elif p.strip().isdigit(): v = int(p.strip()); mr[fn].add((v, v))
                elif fm := re.match(r"^(?:repeated\s+|optional\s+)?(?:map\s*<[^<>]+>|[A-Za-z0-9_.]+)\s+([A-Za-z_]\w*)\s*=\s*(-?\d+)\b[^;]*;", ln):
                    nm, tg = fm.group(1), int(fm.group(2))
                    if tg < 1 or tg > 536870911 or 19000 <= tg <= 19999 or any(a <= tg <= b for a, b in mr[fn]): errs.append(f"{rel}:{fn}.{nm}: reserved/invalid tag {tg}")
                    if tg in mt[fn] or nm in mf[fn]: errs.append(f"{rel}:{fn}: duplicate field/tag {nm}={tg}")
                    mt[fn].add(tg); mf[fn][nm] = tg
        errs.extend(f"BREAKING CHANGE in {rel}:{mn}: removed/renumbered field" for mn, lf in (lock.get("proto_fields", {}).get(rel) or {}).items() if any(mf.get(mn, {}).get(k) != v for k, v in lf.items()))
    return errs
