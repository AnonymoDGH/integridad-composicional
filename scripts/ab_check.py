#!/usr/bin/env python3
"""Compara métricas de una pieza aislada (A) e integrada (B) y detecta PDI.
Uso: python ab_check.py solo.json integrado.json
JSON: {"name":"pieza","metrics":{"clave":numero,...},"defects":["..."]}
"""
import json, sys

def load(p):
    with open(p, encoding='utf-8') as f: return json.load(f)

def main(a, b):
    A, B = load(a), load(b)
    print(f"PIEZA: {A.get('name', '?')}")
    ma, mb = A.get('metrics', {}), B.get('metrics', {})
    regressions = []
    for k, va in ma.items():
        vb = mb.get(k)
        if vb is None:
            regressions.append(f"METRICA PERDIDA {k}: {va} -> ausente"); continue
        if isinstance(va, (int, float)) and isinstance(vb, (int, float)):
            # mayor es mejor; tolerancia minima
            if vb < va - 1e-9: regressions.append(f"REGRESION {k}: {va} -> {vb} ({vb-va:+.4g})")
        elif va != vb:
            regressions.append(f"CAMBIO {k}: {va!r} -> {vb!r}")
    defects = B.get('defects', [])
    print("DEFECTOS_RELACIONALES", len(defects))
    for d in defects: print("  -", d)
    print("REGRESIONES", len(regressions))
    for d in regressions: print("  -", d)
    ok = not regressions and not defects
    print("PDI", "NO" if ok else "SI")
    print("RESULTADO", "PASS" if ok else "FAIL")
    return 0 if ok else 1

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Uso: python ab_check.py solo.json integrado.json"); sys.exit(2)
    sys.exit(main(sys.argv[1], sys.argv[2]))