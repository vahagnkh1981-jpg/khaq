# 22.12 владелец «da»: закваски Завена у Нано -> коды карточек 18156/18157/18158 (граммы).
# Запуск: python zakvaski_kody_ustanovka.py <папка khaq>   (бэкап lists.bak_20261222_zakvaski.json)
import json,os,sys,shutil
D=sys.argv[1]; L=os.path.join(D,'lists.json')
bk=L.replace('.json','.bak_20261222_zakvaski.json')
if not os.path.exists(bk): shutil.copy2(L,bk)
d=json.load(open(L,encoding='utf-8'))
NOV={"բակտերիալ մակարդ  50U մածուն":"18156","Բակտերիալ մակարդ 50 U մածուն":"18156",
     "բակտերիալ մակարդ  քամած մածուն 50 U":"18157","Բակտերիալ մակարդ քամած մածուն 50 U":"18157",
     "բակտերիալ մակարդ թան 50 U":"18158","Բակտերիալ մակարդ թան 50 U":"18158"}
k=d['codes']
for n,c in NOV.items():
    print(f'{n}: {k.get(n,"—")} -> {c}'); k[n]=c
t=L+'.tmp'; json.dump(d,open(t,'w',encoding='utf-8'),ensure_ascii=False); os.replace(t,L)
print('OK коды заквасок заменены')
