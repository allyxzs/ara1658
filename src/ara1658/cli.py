
import json,sys
from .core import compute, DEMO, SERIES
from .server import serve
CHART='<svg xmlns="http://www.w3.org/2000/svg" width="760" height="360" viewBox="0 0 760 360"><rect width="760" height="360" fill="#0b0e16"/><text x="36" y="42" fill="#f4f6fb" font-family="sans-serif" font-size="24" font-weight="bold">ARA 1658 — Nutrition Science Notebook</text><rect x="60" y="236" width="64" height="64" rx="10" fill="#4ade80"/><text x="92" y="228" text-anchor="middle" fill="#e8ecf5" font-size="15">48</text><text x="92" y="326" text-anchor="middle" fill="#aeb8cb" font-size="13">Protein kcal</text><rect x="165" y="60" width="64" height="240" rx="10" fill="#4ade80"/><text x="197" y="52" text-anchor="middle" fill="#e8ecf5" font-size="15">180</text><text x="197" y="326" text-anchor="middle" fill="#aeb8cb" font-size="13">Carbs kcal</text><rect x="270" y="192" width="64" height="108" rx="10" fill="#4ade80"/><text x="302" y="184" text-anchor="middle" fill="#e8ecf5" font-size="15">81</text><text x="302" y="326" text-anchor="middle" fill="#aeb8cb" font-size="13">Fat kcal</text><rect x="375" y="220" width="64" height="80" rx="10" fill="#4ade80"/><text x="407" y="212" text-anchor="middle" fill="#e8ecf5" font-size="15">60</text><text x="407" y="326" text-anchor="middle" fill="#aeb8cb" font-size="13">Fiber g x10</text></svg>\n'
def main(argv=None):
    args=[x for x in (argv or sys.argv[1:]) if not x.startswith("--lang")]
    # drop --lang value if present
    raw=argv or sys.argv[1:]; args=[]; skip=False
    for x in raw:
        if skip: skip=False; continue
        if x=="--lang": skip=True; continue
        if x.startswith("--lang="): continue
        args.append(x)
    if not args or args[0]=="demo": print(json.dumps(compute(DEMO),indent=2,ensure_ascii=False)); return 0
    if args[0]=="--version": print("ara1658 1.0.0"); return 0
    if args[0]=="serve": serve(); return 0
    if args[0]=="grafico":
        if len(args)>1: open(args[1],"w").write(CHART)
        else: sys.stdout.write(CHART)
        return 0
    if args[0]=="analyze":
        data=json.load(open(args[1])) if len(args)>1 else DEMO
        print(json.dumps(compute(data),indent=2,ensure_ascii=False)); return 0
    print("usage: demo | analyze [file.json] | grafico [out.svg] | serve | --version",file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
