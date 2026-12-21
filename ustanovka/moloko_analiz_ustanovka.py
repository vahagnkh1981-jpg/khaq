# 21.12 Табло молока Нано: анализ общего молока по группе (поле «a»: {группа: {y: жир %, s: СОМО %}}), обязательно.
# Запуск: python moloko_analiz_ustanovka.py <папка khaq>   (бэкапы *.bak_20261221_analiz)
import os,sys,shutil,py_compile
D=sys.argv[1]; B=os.path.join(D,'khaq_bot.py'); S=os.path.join(D,'sravnenie.py')
for f in [B,S]:
    bk=f.replace('.py','.bak_20261221_analiz.py')
    if os.path.exists(f) and not os.path.exists(bk): shutil.copy2(f,bk)
def zapis(f,s):
    open(f+'.tmp','w',encoding='utf-8').write(s); py_compile.compile(f+'.tmp',doraise=True); os.replace(f+'.tmp',f)
s=open(B,encoding='utf-8').read()
if 'a_yugh' not in s:
    A='            # 09.12: взятые сдатчиком продукты'
    assert s.count(A)==1, 'якорь stroki milk не найден'
    s=s.replace(A,
        '            # 21.12 (владелец): анализ общего молока группы — жир % и СОМО %, поле «a» табло молока\n'
        '            an = (p.get("a") or {}).get(str(g)) or {}\n'
        '            for pk, nm_a in (("y", "a_yugh"), ("s", "a_somo")):\n'
        '                if str(an.get(pk) or "").strip():\n'
        '                    R.append({"tablo": t, "gruppa": gr, "poziciya": "Ընդ. կաթ (անալիզ)", "kod_AS": "", "ed": "%", "pole": nm_a,\n'
        '                              "znachenie": str(an[pk]).strip(), "novoe": False, "partiya": ""})\n'+A,1)
    T='r["pole"] not in ("w_obshch", "vzyal")]'
    assert s.count(T)==1, 'якорь tekst milk не найден'
    s=s.replace(T,'r["pole"] not in ("w_obshch", "vzyal", "a_yugh", "a_somo")]',1)
    U='            vsego_k += k; vsego_w += ww; vsego_m += m\n'
    assert s.count(U)==1, 'якорь итога milk не найден'
    s=s.replace(U,
        '            an = (p.get("a") or {}).get(str(g)) or {}\n'
        '            h.append(f"  🧪 Общее молоко: жир {an.get(\'y\') or \'—\'}% · СОМО {an.get(\'s\') or \'—\'}%")\n'+U,1)
    zapis(B,s)
    print('khaq_bot.py: анализ молока добавлен')
if os.path.exists(S):
    s=open(S,encoding='utf-8').read(); ch=False
    T='if r["pole"] in ("w_obshch", "vzyal"):'
    if T in s:
        s=s.replace(T,'if r["pole"] in ("w_obshch", "vzyal", "a_yugh", "a_somo"):',1); ch=True
    T2='r["pole"] in ("vyhod", "raschet", "massa_kg", "komment")'
    if T2 in s:
        s=s.replace(T2,'r["pole"] in ("vyhod", "raschet", "massa_kg", "komment", "zt_vyhod")',1); ch=True
    if ch: zapis(S,s); print('sravnenie.py: новые поля не считаются сырьём/сдатчиком')
    else: print('sravnenie.py: уже исправлен или якоря нет')
print('OK analiz установлено')
