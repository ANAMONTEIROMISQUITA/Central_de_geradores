"""Lógica dos geradores. Tudo aqui gera dados FICTÍCIOS para testes."""
import random
import string
from datetime import date

rng = random.SystemRandom()
HOJE = date.today().isoformat()

MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
         "agosto", "setembro", "outubro", "novembro", "dezembro"]

DDDS = [11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 24, 27, 28, 31, 32, 33, 34, 35,
        37, 38, 41, 42, 43, 44, 45, 46, 47, 48, 49, 51, 53, 54, 55, 61, 62, 63, 64,
        65, 66, 67, 68, 69, 71, 73, 74, 75, 77, 79, 81, 82, 83, 84, 85, 86, 87, 88,
        89, 91, 92, 93, 94, 95, 96, 97, 98, 99]

ESPECIAIS = "!@#$%&*?+-_=.,;:"
ALFANUM = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"


class ErroDeEntrada(ValueError):
    pass


QTD = {"nome": "qtd", "rotulo": "Quantidade", "tipo": "number", "padrao": 5, "min": 1, "max": 50}

GERADORES = {
    "cpf": {
        "nome": "CPF", "icone": "✌️", "textura": "felpa", "cor": "#8db4ee",
        "desc": "Números válidos pelo cálculo dos dígitos verificadores.",
        "campos": [
            QTD,
            {"nome": "regiao", "rotulo": "Região fiscal", "tipo": "select", "padrao": "", "opcoes": [
                ("", "Qualquer"), ("0", "RS"), ("1", "DF, GO, MS, MT, TO"),
                ("2", "AC, AP, AM, PA, RO, RR"), ("3", "CE, MA, PI"),
                ("4", "AL, PB, PE, RN"), ("5", "BA, SE"), ("6", "MG"),
                ("7", "ES, RJ"), ("8", "SP"), ("9", "PR, SC")]},
            {"nome": "mascara", "rotulo": "Com pontos e traço", "tipo": "checkbox", "padrao": True},
        ],
    },
    "cnpj": {
        "nome": "CNPJ", "icone": "💗", "textura": "tweed", "cor": "#ec3f87",
        "desc": "Válido, no formato numérico ou no novo alfanumérico.",
        "campos": [
            QTD,
            {"nome": "alfa", "rotulo": "Alfanumérico (novo formato)", "tipo": "checkbox", "padrao": False},
            {"nome": "mascara", "rotulo": "Com pontos, barra e traço", "tipo": "checkbox", "padrao": True},
        ],
    },
    "rg": {
        "nome": "RG", "icone": "🍀", "textura": "tricot", "cor": "#5dbb63",
        "desc": "Formato de São Paulo, com dígito verificador.",
        "campos": [
            QTD,
            {"nome": "mascara", "rotulo": "Com pontos e traço", "tipo": "checkbox", "padrao": True},
        ],
    },
    "cep": {
        "nome": "CEP", "icone": "📮", "textura": "xadrez", "cor": "#7b4bb7",
        "desc": "Oito dígitos aleatórios. Não aponta para endereços reais.",
        "campos": [
            QTD,
            {"nome": "mascara", "rotulo": "Com traço", "tipo": "checkbox", "padrao": True},
        ],
    },
    "telefone": {
        "nome": "Telefone", "icone": "📞", "textura": "pelucia", "cor": "#f6df4a",
        "desc": "Celular ou fixo, com DDD brasileiro existente.",
        "campos": [
            QTD,
            {"nome": "tipo", "rotulo": "Tipo", "tipo": "select", "padrao": "celular", "opcoes": [
                ("celular", "Celular"), ("fixo", "Fixo"), ("ambos", "Misturar os dois")]},
            {"nome": "ddd", "rotulo": "DDD", "tipo": "select", "padrao": "", "opcoes":
                [("", "Qualquer")] + [(str(d), str(d)) for d in DDDS]},
            {"nome": "mascara", "rotulo": "Com parênteses e traço", "tipo": "checkbox", "padrao": True},
            {"nome": "pais", "rotulo": "Com +55", "tipo": "checkbox", "padrao": False},
        ],
    },
    "senha": {
        "nome": "Senha", "icone": "🔐", "textura": "xadrez-claro", "cor": "#b9a3ea",
        "desc": "Escolha entre letras, números e caracteres especiais.",
        "campos": [
            {"nome": "qtd", "rotulo": "Quantidade", "tipo": "number", "padrao": 3, "min": 1, "max": 50},
            {"nome": "tamanho", "rotulo": "Tamanho", "tipo": "number", "padrao": 16, "min": 4, "max": 128},
            {"nome": "minusculas", "rotulo": "Letras minúsculas", "tipo": "checkbox", "padrao": True},
            {"nome": "maiusculas", "rotulo": "Letras maiúsculas", "tipo": "checkbox", "padrao": True},
            {"nome": "numeros", "rotulo": "Números", "tipo": "checkbox", "padrao": True},
            {"nome": "especiais", "rotulo": "Caracteres especiais", "tipo": "checkbox", "padrao": True},
        ],
    },
    "data": {
        "nome": "Data", "icone": "📅", "textura": "liso", "cor": "#f2873a",
        "desc": "Datas aleatórias dentro do período que você escolher.",
        "campos": [
            QTD,
            {"nome": "de", "rotulo": "De", "tipo": "date", "padrao": "2000-01-01"},
            {"nome": "ate", "rotulo": "Até", "tipo": "date", "padrao": HOJE},
            {"nome": "formato", "rotulo": "Formato", "tipo": "select", "padrao": "br", "opcoes": [
                ("br", "31/12/2024"), ("iso", "2024-12-31"), ("us", "12/31/2024"),
                ("extenso", "31 de dezembro de 2024")]},
        ],
    },
    "horario": {
        "nome": "Horário", "icone": "⏰", "textura": "liso", "cor": "#3aa7a0",
        "desc": "Horas aleatórias dentro da faixa que você escolher.",
        "campos": [
            QTD,
            {"nome": "de", "rotulo": "A partir de", "tipo": "time", "padrao": "00:00"},
            {"nome": "ate", "rotulo": "Até", "tipo": "time", "padrao": "23:59"},
            {"nome": "formato", "rotulo": "Formato", "tipo": "select", "padrao": "24", "opcoes": [
                ("24", "24 horas (15:07)"), ("12", "12 horas (03:07 PM)")]},
            {"nome": "segundos", "rotulo": "Com segundos", "tipo": "checkbox", "padrao": False},
        ],
    },
}


def _dv_cpf(nums): #cpf
    peso = len(nums) + 1
    soma = sum(n * (peso - i) for i, n in enumerate(nums))
    r = (soma * 10) % 11
    return 0 if r == 10 else r


def _cpf(p):
    saida = []
    for _ in range(p["qtd"]):
        while True:
            base = [rng.randint(0, 9) for _ in range(9)]
            if p["regiao"] != "":
                base[8] = int(p["regiao"])
            if len(set(base)) > 1:
                break
        base.append(_dv_cpf(base))
        base.append(_dv_cpf(base))
        s = "".join(map(str, base))
        saida.append(f"{s[:3]}.{s[3:6]}.{s[6:9]}-{s[9:]}" if p["mascara"] else s)
    return saida


def _dv_cnpj(chars): #cnpj
    pesos = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2][-len(chars):]
    soma = sum((ord(c) - 48) * w for c, w in zip(chars, pesos))
    r = soma % 11
    return "0" if r < 2 else str(11 - r)


def _cnpj(p):
    alfabeto = ALFANUM if p["alfa"] else string.digits
    saida = []
    for _ in range(p["qtd"]):
        while True:
            base = "".join(rng.choice(alfabeto) for _ in range(8))
            if set(base) != {"0"}:
                break
        base += "0001"
        base += _dv_cnpj(base)
        base += _dv_cnpj(base)
        saida.append(f"{base[:2]}.{base[2:5]}.{base[5:8]}/{base[8:12]}-{base[12:]}" if p["mascara"] else base)
    return saida


def _rg(p): #rg
    saida = []
    for _ in range(p["qtd"]):
        nums = [rng.randint(1, 9)] + [rng.randint(0, 9) for _ in range(7)]
        soma = sum(n * (i + 2) for i, n in enumerate(nums))
        dv = 11 - (soma % 11)
        dv = "X" if dv == 10 else "0" if dv == 11 else str(dv)
        s = "".join(map(str, nums)) + dv
        saida.append(f"{s[:2]}.{s[2:5]}.{s[5:8]}-{s[8]}" if p["mascara"] else s)
    return saida


def _cep(p): #cep
    saida = []
    for _ in range(p["qtd"]):
        s = str(rng.randint(1, 9)) + "".join(str(rng.randint(0, 9)) for _ in range(7))
        saida.append(f"{s[:5]}-{s[5:]}" if p["mascara"] else s)
    return saida


def _telefone(p): #telefone
    saida = []
    for _ in range(p["qtd"]):
        ddd = p["ddd"] or str(rng.choice(DDDS))
        celular = p["tipo"] == "celular" or (p["tipo"] == "ambos" and rng.random() < 0.5)
        if celular:
            num = "9" + str(rng.randint(6, 9)) + "".join(str(rng.randint(0, 9)) for _ in range(7))
            corpo = f"{num[:5]}-{num[5:]}" if p["mascara"] else num
        else:
            num = str(rng.randint(2, 5)) + "".join(str(rng.randint(0, 9)) for _ in range(7))
            corpo = f"{num[:4]}-{num[4:]}" if p["mascara"] else num
        if p["mascara"]:
            texto = f"({ddd}) {corpo}"
        else:
            texto = f"{ddd}{corpo}"
        saida.append(("+55 " if p["pais"] and p["mascara"] else "+55" if p["pais"] else "") + texto)
    return saida


def _senha(p): #senha
    conjuntos = []
    if p["minusculas"]:
        conjuntos.append(string.ascii_lowercase)
    if p["maiusculas"]:
        conjuntos.append(string.ascii_uppercase)
    if p["numeros"]:
        conjuntos.append(string.digits)
    if p["especiais"]:
        conjuntos.append(ESPECIAIS)
    if not conjuntos:
        raise ErroDeEntrada("Marque pelo menos um tipo de caractere.")
    if p["tamanho"] < len(conjuntos):
        raise ErroDeEntrada(f"Com essas opções, o tamanho mínimo é {len(conjuntos)}.")
    todos = "".join(conjuntos)
    saida = []
    for _ in range(p["qtd"]):
        chars = [rng.choice(c) for c in conjuntos]
        chars += [rng.choice(todos) for _ in range(p["tamanho"] - len(chars))]
        rng.shuffle(chars)
        saida.append("".join(chars))
    return saida


def _parse_data(valor, nome): #data
    try:
        return date.fromisoformat(valor)
    except ValueError:
        raise ErroDeEntrada(f"Data inválida no campo “{nome}”.")


def _data(p):
    de, ate = _parse_data(p["de"], "De"), _parse_data(p["ate"], "Até")
    if de > ate:
        raise ErroDeEntrada("A data inicial precisa ser anterior à final.")
    dias = (ate - de).days
    saida = []
    for _ in range(p["qtd"]):
        d = date.fromordinal(de.toordinal() + rng.randint(0, dias))
        if p["formato"] == "br":
            t = d.strftime("%d/%m/%Y")
        elif p["formato"] == "iso":
            t = d.isoformat()
        elif p["formato"] == "us":
            t = d.strftime("%m/%d/%Y")
        else:
            t = f"{d.day} de {MESES[d.month - 1]} de {d.year}"
        saida.append(t)
    return saida


def _parse_hora(valor, nome): #hora
    try:
        h, m = valor.split(":")[:2]
        h, m = int(h), int(m)
        if not (0 <= h < 24 and 0 <= m < 60):
            raise ValueError
        return h * 60 + m
    except ValueError:
        raise ErroDeEntrada(f"Horário inválido no campo “{nome}”.")


def _horario(p):
    de, ate = _parse_hora(p["de"], "A partir de"), _parse_hora(p["ate"], "Até")
    if de > ate:
        raise ErroDeEntrada("O horário inicial precisa ser anterior ao final.")
    saida = []
    for _ in range(p["qtd"]):
        if p["segundos"]:
            total = rng.randint(de * 60, ate * 60 + 59)
        else:
            total = rng.randint(de, ate) * 60
        h, m, s = total // 3600, (total % 3600) // 60, total % 60
        if p["formato"] == "12":
            sufixo = "AM" if h < 12 else "PM"
            h12 = h % 12 or 12
            t = f"{h12:02d}:{m:02d}" + (f":{s:02d}" if p["segundos"] else "") + f" {sufixo}"
        else:
            t = f"{h:02d}:{m:02d}" + (f":{s:02d}" if p["segundos"] else "")
        saida.append(t)
    return saida


FUNCOES = {"cpf": _cpf, "cnpj": _cnpj, "rg": _rg, "cep": _cep, "telefone": _telefone,
           "senha": _senha, "data": _data, "horario": _horario}


def gerar(slug, args):
    """Valida os parâmetros recebidos (args) e devolve a lista de resultados."""
    campos = GERADORES[slug]["campos"]
    p = {}
    for c in campos:
        bruto = args.get(c["nome"])
        if c["tipo"] == "checkbox":
            p[c["nome"]] = bruto == "true"
        elif c["tipo"] == "number":
            try:
                v = int(bruto if bruto not in (None, "") else c["padrao"])
            except ValueError:
                raise ErroDeEntrada(f"Valor inválido em “{c['rotulo']}”.")
            if not c["min"] <= v <= c["max"]:
                raise ErroDeEntrada(f"“{c['rotulo']}” precisa estar entre {c['min']} e {c['max']}.")
            p[c["nome"]] = v
        elif c["tipo"] == "select":
            v = bruto if bruto is not None else c["padrao"]
            if v not in [o[0] for o in c["opcoes"]]:
                raise ErroDeEntrada(f"Opção inválida em “{c['rotulo']}”.")
            p[c["nome"]] = v
        else:
            p[c["nome"]] = bruto if bruto else c["padrao"]
    return FUNCOES[slug](p)
