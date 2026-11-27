#base conhecimento

sintomas = {
    "nao_liga": "O aparelho não liga de jeito nenhum?",
    "tela_quebrada": "A tela está quebrada ou trincada?",
    "tela_com_linhas": "A tela tem linhas, manchas ou fica piscando?",
    "queda_recente": "O aparelho caiu ou levou uma batida recentemente?",
    "caiu_na_agua": "O aparelho molhou ou teve contato com líquido?",
    "carrega_nao": "O aparelho não carrega?",
    "cabo_ok": "O mesmo carregador funciona em outro aparelho?",
    "cabo_com_defeito": "O carregador também falha em outro aparelho?",
    "bateria_descarrega_rapido": "A bateria descarrega muito rápido?",
    "aparelho_esquentando": "O aparelho esquenta demais?",
    "aparelho_antigo": "O aparelho tem mais de 3 anos de uso?",
    "eh_notebook": "O aparelho é um notebook?",
    "travando": "O aparelho trava com frequência?",
    "lento": "O aparelho está muito lento?",
    "apos_atualizacao": "Os problemas começaram depois de uma atualização?",
    "anun_estranhos": "Aparecem anúncios ou programas que você não instalou?",
    "ruidos_hd": "O notebook faz barulho de cliques vindo do HD?",
    "sem_sinal_wifi": "O aparelho não consegue conectar no Wi-Fi?",
    "outros_dispositivos_conectam": "Outros aparelhos conectam normal na mesma rede?",
    "garantia_ativa": "O aparelho está dentro da garantia?",
    "uso_profissional": "O aparelho é usado para trabalho?",
}

descricoes = {
    "dano_liquido": "Houve dano por líquido",
    "dano_fisico": "Há indício de dano físico",
    "problema_carga": "O problema está na porta de carga",
    "bateria_degradada": "A bateria está degradada pelo desgaste",
    "problema_software": "O problema é de software",
    "diag_troca_tela": "DIAGNÓSTICO: tela danificada. Recomenda-se trocar a tela",
    "diag_defeito_display": "DIAGNÓSTICO: defeito no display por desgaste. Recomenda-se reparo ou troca do display",
    "diag_conector_carga": "DIAGNÓSTICO: conector de carga com defeito. Recomenda-se trocar o conector",
    "diag_troca_cabo": "DIAGNÓSTICO: carregador com defeito. Recomenda-se trocar o carregador",
    "diag_troca_bateria": "DIAGNÓSTICO: bateria ruim. Recomenda-se trocar a bateria",
    "diag_limpeza_cooler": "DIAGNÓSTICO: superaquecimento. Recomenda-se limpeza interna e pasta térmica",
    "diag_oxidacao": "DIAGNÓSTICO: oxidação por líquido. Recomenda-se limpeza ultrassônica",
    "diag_reparo_placa": "DIAGNÓSTICO: possível defeito na placa-mãe. Recomenda-se avaliar a placa",
    "diag_restauracao_sistema": "DIAGNÓSTICO: falha no sistema operacional. Recomenda-se restaurar o sistema",
    "diag_remocao_malware": "DIAGNÓSTICO: vírus/adware. Recomenda-se remover o malware",
    "diag_troca_ssd": "DIAGNÓSTICO: HD com falha. Recomenda-se trocar por SSD",
    "diag_antena_wifi": "DIAGNÓSTICO: módulo Wi-Fi danificado. Recomenda-se trocar o módulo",
    "diag_config_rede": "DIAGNÓSTICO: problema de configuração de rede. Recomenda-se reconfigurar a rede",
    "rec_garantia": "RECOMENDAÇÃO: acionar a garantia do fabricante",
    "rec_prioridade": "RECOMENDAÇÃO: atendimento prioritário",
    "rec_backup": "RECOMENDAÇÃO: fazer backup dos dados antes do reparo",
}

regras = [
    {"id": "R1", "se": ["caiu_na_agua"], "entao": "dano_liquido"},
    {"id": "R2", "se": ["queda_recente"], "entao": "dano_fisico"},
    {"id": "R3", "se": ["dano_liquido"], "entao": "dano_fisico"},
    {"id": "R4", "se": ["tela_quebrada", "queda_recente"], "entao": "diag_troca_tela"},
    {"id": "R5", "se": ["tela_com_linhas", "dano_fisico"], "entao": "diag_troca_tela"},
    {"id": "R6", "se": ["tela_com_linhas", "aparelho_antigo"], "entao": "diag_defeito_display"},
    {"id": "R7", "se": ["carrega_nao", "cabo_ok"], "entao": "problema_carga"},
    {"id": "R8", "se": ["problema_carga"], "entao": "diag_conector_carga"},
    {"id": "R9", "se": ["carrega_nao", "cabo_com_defeito"], "entao": "diag_troca_cabo"},
    {"id": "R10", "se": ["bateria_descarrega_rapido", "aparelho_antigo"], "entao": "bateria_degradada"},
    {"id": "R11", "se": ["bateria_degradada"], "entao": "diag_troca_bateria"},
    {"id": "R12", "se": ["bateria_descarrega_rapido", "aparelho_esquentando"], "entao": "diag_troca_bateria"},
    {"id": "R13", "se": ["aparelho_esquentando", "travando", "eh_notebook"], "entao": "diag_limpeza_cooler"},
    {"id": "R14", "se": ["dano_liquido", "nao_liga"], "entao": "diag_oxidacao"},
    {"id": "R15", "se": ["nao_liga", "dano_fisico"], "entao": "diag_reparo_placa"},
    {"id": "R16", "se": ["travando", "apos_atualizacao"], "entao": "problema_software"},
    {"id": "R17", "se": ["problema_software"], "entao": "diag_restauracao_sistema"},
    {"id": "R18", "se": ["lento", "anun_estranhos"], "entao": "problema_software"},
    {"id": "R19", "se": ["anun_estranhos", "lento"], "entao": "diag_remocao_malware"},
    {"id": "R20", "se": ["ruidos_hd", "eh_notebook"], "entao": "diag_troca_ssd"},
    {"id": "R21", "se": ["sem_sinal_wifi", "queda_recente"], "entao": "diag_antena_wifi"},
    {"id": "R22", "se": ["sem_sinal_wifi", "outros_dispositivos_conectam"], "entao": "diag_config_rede"},
    {"id": "R23", "se": ["garantia_ativa", "bateria_degradada"], "entao": "rec_garantia"},
    {"id": "R24", "se": ["nao_liga", "uso_profissional"], "entao": "rec_prioridade"},
    {"id": "R25", "se": ["diag_restauracao_sistema"], "entao": "rec_backup"},
    {"id": "R26", "se": ["diag_reparo_placa"], "entao": "rec_backup"},
]



#motor de interferencia

def inferir(sintomas_informados):

    fatos = []        
    usadas = {}       

    for s in sintomas_informados:
        fatos.append(s)


    mudou = True
    while mudou:
        mudou = False
        for regra in regras:
            todas_verdadeiras = True
            for premissa in regra["se"]:
                if premissa not in fatos:
                    todas_verdadeiras = False

            if todas_verdadeiras:
                conclusao = regra["entao"]
                if conclusao not in fatos:
                    fatos.append(conclusao)
                    usadas[conclusao] = [regra["id"]]
                    mudou = True
                elif regra["id"] not in usadas.get(conclusao, []):
                    if conclusao in usadas:
                        usadas[conclusao].append(regra["id"])

    return fatos, usadas


def buscar_regra(id_regra):

    for regra in regras:
        if regra["id"] == id_regra:
            return regra
    return None


def por_que(fato):

    print("  Estou perguntando isso porque este sintoma é usado nas regras:")
    for regra in regras:
        if fato in regra["se"]:
            print("    " + regra["id"] + ": SE " + " E ".join(regra["se"])
                  + " ENTÃO " + regra["entao"])


def como(fato, usadas, nivel=0):

    espaco = "    " * nivel
    if fato in usadas:
        for id_regra in usadas[fato]:
            regra = buscar_regra(id_regra)
            print(espaco + descricoes[fato])
            print(espaco + "  pela regra " + id_regra + ": SE "
                  + " E ".join(regra["se"]))
            for premissa in regra["se"]:
                como(premissa, usadas, nivel + 2)
    else:
        print(espaco + sintomas[fato] + " -> SIM (informado pelo cliente)")


def perguntar(fato):
    
    while True:
        resposta = input(sintomas[fato] + " (s/n/p = por que?): ").strip().lower()
        if resposta == "s" or resposta == "n":
            return resposta
        elif resposta == "p":
            por_que(fato)
        else:
            print("  Resposta inválida! Digite s, n ou p.")


def mostrar_regras():

    print("\n=== REGRAS DA BASE DE CONHECIMENTO (" + str(len(regras)) + ") ===")
    for regra in regras:
        print(regra["id"] + ": SE " + " E ".join(regra["se"])
              + " ENTÃO " + regra["entao"])


def fazer_diagnostico():

    print("\nResponda sobre o aparelho do cliente.")
    print("(digite p para saber por que a pergunta está sendo feita)\n")

    informados = []
    for fato in sintomas:
        if perguntar(fato) == "s":
            informados.append(fato)

    fatos, usadas = inferir(informados)

    conclusoes = []
    for fato in fatos:
        if fato.split("_")[0] == "diag" or fato.split("_")[0] == "rec":
            conclusoes.append(fato)

    print("\n=== RESULTADO ===")
    if len(conclusoes) == 0:
        
        print("Não foi possível concluir com as informações fornecidas.")
        print("Encaminhe o aparelho para avaliação presencial.")
        return

    numero = 1
    for fato in conclusoes:
        print(str(numero) + ". " + descricoes[fato])
        numero = numero + 1

    
    while True:
        escolha = input("\nDigite o número de uma conclusão para ver COMO "
                        "chegamos nela (Enter para voltar): ").strip()
        if escolha == "":
            break
        if escolha.isdigit() and 1 <= int(escolha) <= len(conclusoes):
            print()
            numero = int(escolha)
            posicao = numero - 1
            fato_escolhido = conclusoes[posicao]
            como(fato_escolhido, usadas)
        else:
            print("Número inválido!")


def main():
    print("=" * 60)
    print("Tecno - Assistência Técnica (celulares e notebooks)")
    print("Sistema especialista de análise de defeitos")
    print("=" * 60)

    while True:
        print("\n1 - Fazer diagnóstico")
        print("2 - Ver as regras")
        print("0 - Sair")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            fazer_diagnostico()
        elif opcao == "2":
            mostrar_regras()
        elif opcao == "0":
            print("Até logo!")
            break
        else:
            print("Opção inválida!")


if __name__ == "__main__":
    main()
