#!/usr/bin/env python3
"""Read-only first-pass reviewer for systemd service and timer units."""
import argparse,sys
from pathlib import Path
REL={"After","Before","Wants","Requires","Requisite","BindsTo","PartOf","Conflicts"}
def parse(text):
 section="";data={};issues=[]
 for no,raw in enumerate(text.splitlines(),1):
  s=raw.strip()
  if not s or s.startswith(("#",";")):continue
  if s.startswith("[") and s.endswith("]"):section=s[1:-1];data.setdefault(section,{});continue
  if "=" not in s or not section:continue
  k,v=s.split("=",1);k=k.strip();v=v.strip()
  if k in data[section] and k not in ("Environment","EnvironmentFile","ExecStartPre","ExecStartPost","ExecStop"):
   issues.append({"code":"duplicate-directive","line":no,"section":section,"key":k})
  data[section].setdefault(k,[]).append(v)
 if "Service" in data and not data["Service"].get("ExecStart"):issues.append({"code":"missing-execstart","section":"Service"})
 if data.get("Service",{}).get("Type",[""])[-1]=="oneshot" and data["Service"].get("Restart",[""])[-1]=="always":issues.append({"code":"oneshot-restart-always","section":"Service"})
 edges=[]
 for sec,vals in data.items():
  for key in REL:
   for value in vals.get(key,[]):
    for target in value.split():edges.append((target.lstrip("-"),key))
 return {"sections":sorted(data),"issues":issues,"edges":edges}
def mermaid(units):
 lines=["graph TD"]
 for unit,r in units.items():
  for target,key in r["edges"]:lines.append(f'  "{unit}" -->|{key}| "{target}"')
 return "\n".join(lines)+"\n"
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("path");p.add_argument("--mermaid");a=p.parse_args();root=Path(a.path)
 files=[root] if root.is_file() else sorted([*root.glob("*.service"),*root.glob("*.timer")]) if root.is_dir() else []
 if not files:print("systemd-lens: no unit files found",file=sys.stderr);return 2
 units={}
 try:
  for f in files:units[f.name]=parse(f.read_text(encoding="utf-8"))
 except (OSError,UnicodeError) as e:print("systemd-lens:",e,file=sys.stderr);return 2
 errors=0
 for name,r in units.items():
  for issue in r["issues"]:
   print(f"{'ERROR' if issue['code']=='missing-execstart' else 'WARN'} {name}: {issue['code']}")
   errors+=issue["code"]=="missing-execstart"
 if a.mermaid:Path(a.mermaid).write_text(mermaid(units),encoding="utf-8")
 print(f"Units: {len(units)}; errors: {errors}")
 return 1 if errors else 0
if __name__=="__main__":raise SystemExit(main())
