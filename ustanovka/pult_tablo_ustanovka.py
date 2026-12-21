# 21.12 Пульт владельца: табло работников открываются с их цифрами (данные в ?v= вместо #, Telegram затирал #),
# молоко в пульте по новому табло (одно поле k у сдатчика, общий вес группы w_obshch, жир/СОМО общего молока).
# Запуск: python pult_tablo_ustanovka.py <папка analitika>   (бэкап pult_menu.bak_20261221_pult.py)
import os,sys,shutil,py_compile
D=sys.argv[1]; F=os.path.join(D,'pult_menu.py')
bk=F.replace('.py','.bak_20261221_pult.py')
if not os.path.exists(bk): shutil.copy2(F,bk)
s=open(F,encoding='utf-8').read()
if 'moloko_kg' in s:
    print('уже установлено'); sys.exit(0)
def rep(a,b):
    global s
    assert s.count(a)==1, 'якорь не найден: '+a[:70]
    s=s.replace(a,b,1)
rep('            u += "#" + base64.urlsafe_b64encode(json.dumps(sy, ensure_ascii=False, separators=(",", ":")).encode()).decode()',
    '            u += "&v=" + base64.urlsafe_b64encode(json.dumps(sy, ensure_ascii=False, separators=(",", ":")).encode()).decode().rstrip("=")   # 21.12: не в # — Telegram пишет туда свои tgWebApp…')
rep('def khaq_dnya(d):',
'''def _f(x):
    try:
        return float(str(x or 0).replace(",", "."))
    except Exception:
        return 0.0


def moloko_kg(z):
    """21.12: молоко за день — общий вес по группам (w_obshch), иначе сумма по сдатчикам (w, потом k)."""
    st = (z or {}).get("stroki", [])
    for pole in ("w_obshch", "w", "k"):
        v = sum(_f(s.get("znachenie")) for s in st if s.get("pole") == pole)
        if v:
            return v
    return 0.0


def khaq_dnya(d):''')
rep('''    milk = sum(float(s["znachenie"] or 0) for s in (T.get("milk") or {}).get("stroki", []) if s.get("pole") == "w")''',
    '''    milk = moloko_kg(T.get("milk"))''')
rep('''            w = [(s["poziciya"], s["znachenie"]) for s in z["stroki"] if s.get("pole") == "w"]
            L.append(f"   сдатчиков {len(w)}, всего {g(sum(float(x or 0) for _, x in w))} кг")
            L += [f"   • {esc(n)} — {esc(x)} կգ" for n, x in w[:12]]
            if len(w) > 12:
                L.append(f"   … ещё {len(w) - 12}")''',
'''            ld, ob = {}, {}      # 21.12: сдатчики (k=լ/կգ, жир, сомо) и общее молоко группы (вес, жир, СОМО)
            for s in z["stroki"]:
                p_ = s.get("pole")
                if p_ in ("k", "w", "y", "s"):
                    ld.setdefault(s["poziciya"], {})[p_] = s["znachenie"]
                elif p_ in ("w_obshch", "a_yugh", "a_somo"):
                    ob.setdefault(s.get("gruppa", ""), {})[p_] = s["znachenie"]
            L.append(f"   сдатчиков {len(ld)}, всего {g(moloko_kg(z))} кг")
            for gr, o in ob.items():
                L.append(f"   🥛 {esc(gr)}: общее {esc(o.get('w_obshch') or '—')} кг · жир {esc(o.get('a_yugh') or '—')}% · СОМО {esc(o.get('a_somo') or '—')}%")
            for n, o in list(ld.items())[:15]:
                L.append(f"   • {esc(n)} — {esc(o.get('k') or o.get('w') or '—')}" + (f" · жир {esc(o['y'])}%" if o.get("y") else "") + (f" · сомо {esc(o['s'])}" if o.get("s") else ""))
            if len(ld) > 15:
                L.append(f"   … ещё {len(ld) - 15}")''')
open(F+'.tmp','w',encoding='utf-8').write(s); py_compile.compile(F+'.tmp',doraise=True); os.replace(F+'.tmp',F)
print('OK пульт: табло с цифрами работников, молоко по новому табло')
