# Transforme le texte d'une bulle en texte « à prononcer » pour la synthèse vocale.
# La bulle à l'écran garde la notation d'échecs ; la voix lit une version en français parlé.
#   « 3.Dh5 »   -> « trois, dame ache cinq »
#   « 4.Dxf7 »  -> « quatre, dame prend effe sept »
#   « f7 »      -> « effe sept »
import re

PIECES = {"R": "roi", "D": "dame", "T": "tour", "F": "fou", "C": "cavalier"}
COLONNES = {"a": "a", "b": "bé", "c": "cé", "d": "dé", "e": "e", "f": "effe", "g": "gé", "h": "ache"}
CHIFFRES = {"1": "un", "2": "deux", "3": "trois", "4": "quatre", "5": "cinq", "6": "six", "7": "sept", "8": "huit"}
NOMBRES = {**CHIFFRES, "9": "neuf", "10": "dix", "11": "onze", "12": "douze", "13": "treize", "14": "quatorze",
           "15": "quinze", "16": "seize", "17": "dix-sept", "18": "dix-huit", "19": "dix-neuf", "20": "vingt"}

COUP = re.compile(
    r"(?<![\w])(?:(\d{1,2})\.(?:\.\.)?\s*)?"            # numéro du coup : « 3. » ou « 3... »
    r"(O-O-O|O-O|([RDTFC])?([a-h])?([1-8])?(x)?([a-h])([1-8])(?:=([DTFC]))?([+#])?)"
    r"(?![\w])")


def case(col, lig):
    return f"{COLONNES[col]} {CHIFFRES[lig]}"


def _coup(m):
    num, tout, piece, dcol, dlig, prise, col, lig, promo, fin = m.groups()
    mots = []
    if num:
        mots.append(NOMBRES.get(num, num) + ",")
    if tout == "O-O":
        mots.append("petit roque")
    elif tout == "O-O-O":
        mots.append("grand roque")
    else:
        if piece:
            mots.append(PIECES[piece])
        if dcol and dlig:
            mots.append(case(dcol, dlig))
        elif dcol:
            mots.append(COLONNES[dcol])
        if prise:
            mots.append("prend")
        mots.append(case(col, lig))
        if promo:
            mots.append("promotion en " + PIECES[promo])
        if fin == "+":
            mots.append("échec")
        elif fin == "#":
            mots.append("et mat")
    return " ".join(mots) + ","                         # petite pause après chaque coup


def a_prononcer(texte):
    t = COUP.sub(_coup, texte)
    t = re.sub(r",\s*([.!?:;,])", r"\1", t)              # pas de virgule devant une ponctuation
    t = re.sub(r",\s*$", "", t)
    t = t.replace("…", ", ").replace("...", ", ")
    t = t.replace("?!", " ?").replace("!?", " !")
    t = re.sub(r",(\s*,)+", ",", t)                     # jamais de double virgule
    t = re.sub(r"\s+", " ", t).strip()
    return t


if __name__ == "__main__":
    for s in ["Le coup du berger, c'est un mat très rapide qui vise la case f7. Regarde !",
              "1.e4 e5 2.Fc4 Cc6", "3.Dh5 : la dame et le fou visent tous les deux f7.",
              "J'attaque la dame avec 3...Cf6 !", "Erreur ! 4.Dxf7 échec et mat. Le fou c4 protège la dame.",
              "Mat en 4 coups ?! Comment je l'évite ?", "La dame recule en f3… et vise encore f7.",
              "O-O puis Txe8+ et Dxh7#"]:
        print(s, "\n   ->", a_prononcer(s))
