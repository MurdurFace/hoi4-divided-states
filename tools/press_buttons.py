"""press_buttons.py <mod copy>: every month each country that has a panel presses open buttons at random (PROBE press). It also reports, once per country,
buttons that were open (PROBE open), a closed button with no reason given (PROBE mute), and a panel with more rows than it has room for (PROBE rows)."""
import sys,re,glob; M=sys.argv[1]

def blocks(t,start):          # name -> bodies of the blocks directly in t
    out,i,r={},start,re.compile(r'\s*(?:(\w+)\s*=\s*(\{|"[^"]*"|[^\s{}]+)|(\S+))')
    while m:=r.match(t,i):
        i=m.end()
        if m[2]=="{":
            d=1
            while d: d+={"{":1,"}":-1}.get(t[i],0); i+=1
            out.setdefault(m[1],[]).append(t[m.end():i-1])
    return out
P=int(__import__("os").environ.get("CHANCE","12"))
E=[]; D=[]
D.append('probe_state = { set_temp_variable = { ps = 0 } set_temp_variable = { pf = 0 } set_temp_variable = { pw = 0 } if = { limit = { is_subject = yes } set_temp_variable = { ps = 1 } } if = { limit = { is_in_faction = yes } set_temp_variable = { pf = 1 } } if = { limit = { is_faction_leader = yes } set_temp_variable = { pf = 2 } } if = { limit = { has_war = yes } set_temp_variable = { pw = 1 } } if = { limit = { has_civil_war = yes } set_temp_variable = { pw = 2 } } }')
n=0
for f in sorted(glob.glob(M+"/common/scripted_guis/*.txt")):
    k=f.split("/")[-1][:-4]; t=re.sub(r"#[^\n]*","",open(f).read())
    guis=blocks(blocks(t,0)["scripted_gui"][0],0); g=blocks(list(guis.values())[0][0],0)
    cat=[]
    for c in glob.glob(M+"/common/decisions/categories/*.txt"):
        for name,b in blocks(re.sub(r"#[^\n]*","",open(c).read()),0).items():
            if re.search(r"scripted_gui = "+list(guis)[0]+r"\b",b[0]): cat=blocks(b[0].replace("\n"," "),0) if 0 else b[0]
    vis=re.search(r"visible = \{(.*)\}\s*\n\s*visible_when",cat or "") or re.search(r"visible = \{(.*)\}",cat or "")
    who=vis[1] if vis else ""
    who=re.sub(r"is_ai = no|check_variable = \{ \w+_rows = \d+ \}","",who)
    tr=blocks(g.get("triggers",[""])[0],0); ef=blocks(g.get("effects",[""])[0],0)
    sl=M+"/common/scripted_localisation/"+k+".txt"; why={}
    try:
        s=re.sub(r"#[^\n]*","",open(sl).read())
        for b in blocks(s,0).get("defined_text",[]):
            nm=re.search(r"name = (\w+)_why",b)
            if nm: why[nm[1]]=[x for x in (blocks(y,0).get("trigger",[""])[0].strip() for y in blocks(b,0).get("text",[])) if x]
    except FileNotFoundError: pass
    one=[]
    if len(guis)>1 or "_p_" in k: one.append(f"if = {{ limit = {{ check_variable = {{ {k}_rows > {len(guis)} }} NOT = {{ has_country_flag = pr_{k} }} }} set_country_flag = pr_{k} log = \"PROBE rows {k} [THIS.GetTag] [?{k}_rows|0] of {len(guis)}\" }}")
    for name,body in ef.items():
        b=name[:-6]
        if not name.endswith("_click") or re.search(r"\bv\b",body[0]) or re.search(r"\bv\b",tr.get(name+"_enabled",[""])[0]): print("skip",k,name); continue
        n+=1; en=tr.get(name+"_enabled",["always = yes"])[0]; seen=tr.get(b+"_visible",["always = yes"])[0]; q=f"{k}__{b}"
        one.append(f"if = {{ limit = {{ {seen} {en} }} if = {{ limit = {{ NOT = {{ has_country_flag = po_{n} }} }} set_country_flag = po_{n} log = \"PROBE open {q} [THIS.GetTag]\" }} random = {{ chance = {P} probe_state = yes log = \"PROBE press {q} [THIS.GetTag] [GetDateText] sub[?ps|0] fac[?pf|0] war[?pw|0] [THIS.GetRulingIdeology]\" {body[0]} }} }}")
        w=[x for x in why.get(k+"_"+b[2:],[])]
        if w and all(w): one.append(f"else_if = {{ limit = {{ {seen} NOT = {{ has_country_flag = pm_{n} }} NOT = {{ OR = {{ "+" ".join(f"AND = {{ {x} }}" for x in w)+f" }} }} }} set_country_flag = pm_{n} log = \"PROBE mute {q} [THIS.GetTag] [GetDateText]\" }}")
    D.append(f"probe_{k} = {{\n{k}_update = yes\n"+"\n".join(one)+"\n}" if re.search(rf"^{k}_update\b",open(glob.glob(M+f"/common/scripted_effects/{k}_effects.txt")[0]).read() if glob.glob(M+f"/common/scripted_effects/{k}_effects.txt") else "",re.M) else f"probe_{k} = {{\n"+"\n".join(one)+"\n}")
    E.append(f"if = {{ limit = {{ {who} }} probe_{k} = yes }}")
    print(k,"|",who.strip()[:90],"|",len(ef))
open(M+"/common/scripted_effects/zz_probe.txt","w").write("\n".join(D))
open(M+"/common/on_actions/dsa_zz_probe.txt","w").write("on_actions = { on_monthly = { effect = { if = { limit = { date > 1936.1.20 } hidden_effect = {\n"+"\n".join(E)+"\n} } } } }")
print(n,"buttons")
