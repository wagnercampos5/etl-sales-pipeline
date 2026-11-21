def limpar_preco(valor_str: str) -> float:
    limpo = valor_str.replace("R$", "").strip()
    if "," in limpo:
        limpo = limpo.replace(".", "").replace(",", ".")
    return float(limpo)

def transformar_dados(dados_brutos: list[dict]) -> tuple[list[dict], list[str]]:
    dados_limpos = []
    erros = []
    for item in dados_brutos:
        linha_num = item.get("linha_origem", "?")
        try:
            cliente = item["cliente"].strip().title()
            produto = item["produto"].strip().title()
            if not cliente or not produto:
                raise ValueError("Cliente ou produto vazio")
            quantidade = int(item["quantidade"])
            if quantidade <= 0:
                raise ValueError("Quantidade deve ser maior que zero")
            preco_unitario = limpar_preco(item["preco_unitario"])
            valor_total = round(quantidade * preco_unitario, 2)
            categoria_ticket = "Alto valor" if valor_total >= 2000 else "Padrão"
            dados_limpos.append({
                "id_venda": int(item["id_venda"]),
                "data": item["data"].strip(),
                "cliente": cliente,
                "produto": produto,
                "quantidade": quantidade,
                "preco_unitario": preco_unitario,
                "valor_total": valor_total,
                "categoria_ticket": categoria_ticket
            })
        except Exception as erro:
            erros.append(f"Linha {linha_num} (ID {item.get('id_venda')}): {erro}")
    return dados_limpos, erros