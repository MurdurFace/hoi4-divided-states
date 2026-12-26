"""The game's text is in American spelling (docs/conventions.md). check.py refuses the British forms listed here.

Names keep their own spelling: KEEP lists them.
"""
from __future__ import annotations

import re

_OUR = "labour harbour neighbour favour honour colour armour rumour parlour behaviour endeavour vapour odour vigour rigour humour savour splendour candour clamour ardour fervour demeanour misdemeanour"
_ISE = ("recogn organ mobil steril deput author apolog natural federal mechan motor subsid penal collectiv terror sympath fertil "
        "reorgan demobil central industrial modern national civil real critic emphas standard legal neutral stabil general special "
        "summar util final minim maxim econom patron ideal equal memor symbol capital social militar normal liberal decentral "
        "demoral coloni colon revital scrutin jeopard monopol galvan pressur hospital immun character popular unional victim agon antagon")
_LL = ("cancel quarrel fuel refuel travel barrel enamel model label level signal marshal martial counsel tunnel channel shovel "
       "marvel jewel panel rival total duel dial pedal funnel towel")
_WORDS = {
    "programme": "program", "cheque": "check", "aeroplane": "airplane", "aluminium": "aluminum", "defence": "defense", "offence": "offense",
    "licence": "license", "pretence": "pretense", "centre": "center", "theatre": "theater", "metre": "meter", "kilometre": "kilometer",
    "litre": "liter", "fibre": "fiber", "calibre": "caliber", "manoeuvre": "maneuver", "tyre": "tire", "kerb": "curb", "gaol": "jail", "storey": "story", "plough": "plow",
    "mould": "mold", "moulder": "molder", "draught": "draft", "draughtsman": "draftsman", "draughtsmen": "draftsmen", "grey": "gray",
    "practise": "practice", "analyse": "analyze", "paralyse": "paralyze", "catalogue": "catalog", "afterwards": "afterward", "towards": "toward",
    "whilst": "while", "amongst": "among", "enrol": "enroll", "fulfil": "fulfill", "instal": "install", "skilful": "skillful",
    "judgement": "judgment", "sceptic": "skeptic", "sceptical": "skeptical", "pyjamas": "pajamas", "cosy": "cozy", "woollen": "woolen",
    "marvellous": "marvelous", "jewellery": "jewelry", "axeman": "axman", "traveller": "traveler", "armourer": "armorer", "armoury": "armory", "armouries": "armories",
    "enrolment": "enrollment", "instalment": "installment", "fulfilment": "fulfillment", "skilfully": "skillfully",
}
KEEP = ["National Defence", "Defence Scheme", "Grey County", "Centre County", "Majestic Theatre", "Palmetto Aeroplane", "Mad River Aeroplane"]


def _table() -> dict[str, str]:
    t = {}
    for w, us in _WORDS.items():
        t |= {w: us, w + "s": us + ("es" if us.endswith("s") and not w.endswith("s") else "s")}
        if w.endswith("e"):
            stem, ustem = w[:-1], us[:-1] if us.endswith("e") else us
            double = us == "program"
            t |= {w + "d": ustem + ("med" if double else "ed"), stem + "ing": ustem + ("ming" if double else "ing")}
        elif w in ("plough", "mould", "draught"):
            t |= {w + "ed": us + "ed", w + "ing": us + "ing"}
    t["storeys"], t["storeyed"] = "stories", "storied"
    t["centring"], t["centred"], t["manoeuvring"], t["manoeuvrable"] = "centering", "centered", "maneuvering", "maneuverable"
    for w in _OUR.split():
        us = w[:-3] + "or"
        for end in ("", "s", "ed", "ing", "er", "ers", "ful", "less", "able", "ably", "ite", "ites", "hood", "hoods", "ly"):
            t[w + end] = us + end
    for s in _ISE.split():
        for end in ("e", "es", "ed", "er", "ers", "ing", "ation", "ations", "able"):
            t[s + "is" + end] = s + "iz" + end
    for s in _LL.split():
        for end in ("ed", "ing", "er", "ers"):
            t[s + "l" + end] = s + end
    return t


AMERICAN = _table()
_WORD = re.compile(r"(?<![\w$.\[£])[A-Za-z]+(?![\w$])")
_KEEP = re.compile("|".join(map(re.escape, KEEP)))


def american(text: str) -> str:
    """The text with British spellings changed, names left alone."""
    def fix(m: re.Match) -> str:
        w = m[0]
        us = AMERICAN.get(w.lower())
        if not us:
            return w
        return us.upper() if w.isupper() and len(w) > 1 else us.capitalize() if w[0].isupper() else us

    out, at = [], 0
    for k in _KEEP.finditer(text):
        out += [_WORD.sub(fix, text[at:k.start()]), k[0]]
        at = k.end()
    return "".join(out + [_WORD.sub(fix, text[at:])])
