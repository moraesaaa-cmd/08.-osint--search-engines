"""
Gera o Relatorio Investigativo Preliminar de Jequitinhonha/MG em PDF.

Baseado exclusivamente em fontes publicas verificaveis. Tudo nao localizado
e marcado explicitamente. Nenhuma afirmacao definitiva contra pessoas reais.
"""

from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle,
    KeepTogether, ListFlowable, ListItem,
)


OUTPUT = "/home/user/08.-osint--search-engines/Relatorio_Investigativo_Jequitinhonha_Licitacoes_Consorcios_Vinculos.pdf"


# ------------------------------------------------------------------
# ESTILOS
# ------------------------------------------------------------------
styles = getSampleStyleSheet()

H1 = ParagraphStyle('H1', parent=styles['Heading1'],
                   fontName='Helvetica-Bold', fontSize=16,
                   textColor=colors.HexColor('#0B2545'),
                   spaceBefore=18, spaceAfter=10, leading=20)
H2 = ParagraphStyle('H2', parent=styles['Heading2'],
                   fontName='Helvetica-Bold', fontSize=13,
                   textColor=colors.HexColor('#13315C'),
                   spaceBefore=14, spaceAfter=6, leading=16)
H3 = ParagraphStyle('H3', parent=styles['Heading3'],
                   fontName='Helvetica-Bold', fontSize=11,
                   textColor=colors.HexColor('#1B4079'),
                   spaceBefore=10, spaceAfter=4, leading=14)
BODY = ParagraphStyle('Body', parent=styles['BodyText'],
                     fontName='Helvetica', fontSize=9.5,
                     leading=13, alignment=TA_JUSTIFY,
                     spaceAfter=6)
SMALL = ParagraphStyle('Small', parent=BODY, fontSize=8, leading=10.5)
CAPA_TIT = ParagraphStyle('CapaTit', parent=styles['Title'],
                         fontName='Helvetica-Bold', fontSize=22,
                         textColor=colors.HexColor('#0B2545'),
                         alignment=TA_CENTER, leading=26, spaceAfter=18)
CAPA_SUB = ParagraphStyle('CapaSub', parent=styles['Title'],
                         fontName='Helvetica', fontSize=14,
                         textColor=colors.HexColor('#13315C'),
                         alignment=TA_CENTER, leading=18, spaceAfter=10)
AVISO = ParagraphStyle('Aviso', parent=BODY, fontSize=9,
                      textColor=colors.HexColor('#8B0000'),
                      alignment=TA_CENTER, leading=12,
                      borderWidth=0.5, borderColor=colors.HexColor('#8B0000'),
                      borderPadding=8, spaceBefore=14, spaceAfter=14)
CODE = ParagraphStyle('Code', parent=BODY, fontName='Courier',
                     fontSize=8, leading=10,
                     backColor=colors.HexColor('#F2F2F2'),
                     borderPadding=6, borderWidth=0.3,
                     borderColor=colors.HexColor('#CCCCCC'))


# ------------------------------------------------------------------
# UTILS
# ------------------------------------------------------------------
def P(txt, style=BODY):
    return Paragraph(txt, style)


def tabela(dados, col_widths=None, header_bg='#0B2545', header_fg='#FFFFFF',
           font_size=8.5):
    t = Table(dados, colWidths=col_widths, repeatRows=1)
    ts = TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor(header_bg)),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.HexColor(header_fg)),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), font_size),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('GRID', (0, 0), (-1, -1), 0.3, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1),
         [colors.white, colors.HexColor('#F7F7F7')]),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ])
    t.setStyle(ts)
    return t


def wrap_cell(text, style=None):
    """Converte string em Paragraph para permitir wrapping em cells."""
    if style is None:
        style = ParagraphStyle('cell', fontName='Helvetica', fontSize=8,
                              leading=10, alignment=TA_LEFT)
    return Paragraph(text, style)


CELL = ParagraphStyle('Cell', fontName='Helvetica', fontSize=8,
                     leading=10, alignment=TA_LEFT)
CELL_B = ParagraphStyle('CellB', fontName='Helvetica-Bold', fontSize=8,
                       leading=10, alignment=TA_LEFT)


def C(t):
    return wrap_cell(t, CELL)


def CB(t):
    return wrap_cell(t, CELL_B)


# ------------------------------------------------------------------
# RODAPE E NUMERACAO
# ------------------------------------------------------------------
def _footer(canvas, doc):
    canvas.saveState()
    canvas.setFont('Helvetica', 7.5)
    canvas.setFillColor(colors.HexColor('#666666'))
    canvas.drawString(2 * cm, 1.2 * cm,
                     "Relatorio Investigativo Preliminar "
                     "- Jequitinhonha/MG - Fontes publicas - "
                     "Documento sem carater acusatorio.")
    canvas.drawRightString(A4[0] - 2 * cm, 1.2 * cm,
                          f"Pag. {doc.page}")
    canvas.restoreState()


# ------------------------------------------------------------------
# CONTEUDO
# ------------------------------------------------------------------
story = []


# =========== CAPA ===========
story.append(Spacer(1, 4 * cm))
story.append(P("RELATORIO INVESTIGATIVO PRELIMINAR", CAPA_TIT))
story.append(P("Administracao Municipal de Jequitinhonha / MG", CAPA_SUB))
story.append(P("Licitacoes, contratacoes diretas, consorcios publicos, "
              "vinculos e riscos juridicos", CAPA_SUB))
story.append(Spacer(1, 2 * cm))

capa_meta = [
    [CB('Municipio investigado'), C('Jequitinhonha / MG - IBGE 3135803')],
    [CB('Periodo de analise'), C('2021-2026 (com retroacao quando relevante)')],
    [CB('Data de emissao'), C(datetime.now().strftime('%d/%m/%Y'))],
    [CB('Natureza do documento'), C('Relatorio investigativo preliminar, '
                                    'baseado exclusivamente em fontes publicas. '
                                    'Nao constitui acusacao, peca processual ou '
                                    'parecer definitivo.')],
    [CB('Base legal de pesquisa'), C('Lei 12.527/2011 (LAI), CF/88 art. 5, XIV e '
                                     'XXXIII, Lei 14.133/2021, Lei 11.107/2005, '
                                     'Lei 8.429/1992, Lei 13.709/2018 (LGPD - '
                                     'tratamento de dados sob interesse publico).')],
    [CB('Destinatario sugerido'), C('Advogados, jornalistas investigativos, '
                                    'auditores publicos, controle externo, '
                                    'Ministerio Publico, vereadores e cidadaos.')],
]
story.append(tabela(capa_meta, col_widths=[5 * cm, 11 * cm], font_size=9))
story.append(Spacer(1, 1 * cm))
story.append(P(
    "AVISO LEGAL E METODOLOGICO. Este documento e um <b>relatorio preliminar</b> "
    "construido com fontes publicas localizadas em buscas abertas e portais "
    "oficiais. Nenhum fato aqui descrito constitui <b>acusacao formal</b>, "
    "imputacao de crime, improbidade, fraude ou enriquecimento ilicito. "
    "Hipoteses investigativas sao apresentadas exclusivamente como pontos "
    "de atencao para apuracao por orgaos competentes (Ministerio Publico, "
    "Tribunal de Contas, Controladoria, Camara Municipal). "
    "Pessoas nominalmente citadas sao agentes publicos, candidatos eleitorais "
    "ou prestadores cujos vinculos com a Administracao Publica sao, por "
    "natureza, publicos. Dados pessoais sensiveis foram preservados.",
    AVISO))
story.append(PageBreak())


# =========== SUMARIO ===========
story.append(P("Sumario", H1))
sumario_dados = [
    [CB("1."), C("Sumario Executivo")],
    [CB("2."), C("Metodologia")],
    [CB("3."), C("Escopo")],
    [CB("4."), C("Nucleo politico-administrativo identificado")],
    [CB("5."), C("Setor de Licitacoes, contratos e equipes tecnicas")],
    [CB("6."), C("Consorcios publicos com participacao de Jequitinhonha/MG")],
    [CB("7."), C("Analise especifica: Nilo Barbuda Souto e os consorcios "
                "publicos - foco CIMVAJER")],
    [CB("8."), C("Analise especifica: Secretario de Saude Henrique Ramos de "
                "Sousa e a medica Barbara Dias Brito - hipotese de conflito "
                "de interesse")],
    [CB("9."), C("Licitacoes municipais identificadas")],
    [CB("10."), C("Contratacoes diretas, dispensas, inexigibilidades e "
                 "credenciamentos")],
    [CB("11."), C("Empresas contratadas - analise cadastral preliminar")],
    [CB("12."), C("Correlacoes entre pessoas, empresas e consorcios")],
    [CB("13."), C("Fluxos financeiros e estrutura orcamentaria")],
    [CB("14."), C("Diagramas de rede e fluxogramas")],
    [CB("15."), C("Achados investigativos estruturados")],
    [CB("16."), C("Matriz de risco consolidada")],
    [CB("17."), C("Enquadramento juridico preliminar")],
    [CB("18."), C("Documentos faltantes e diligencias necessarias")],
    [CB("19."), C("Pedidos de LAI prontos para protocolo")],
    [CB("20."), C("Recomendacoes de encaminhamento")],
    [CB("21."), C("Conclusao tecnica")],
    [CB("22."), C("Anexos, fontes e codigos de diagramas")],
]
story.append(tabela(sumario_dados, col_widths=[1.5 * cm, 14.5 * cm],
                   font_size=9))
story.append(PageBreak())


# =========== 1. SUMARIO EXECUTIVO ===========
story.append(P("1. Sumario Executivo", H1))

story.append(P("1.1 Pessoas centrais identificadas", H2))
story.append(P(
    "Foram confirmados documentalmente, em fontes publicas, os seguintes "
    "agentes publicos da Administracao Municipal de Jequitinhonha/MG e de "
    "consorcios publicos correlatos:",
    BODY))

resumo_pessoas = [
    [CB("Pessoa"), CB("Posicao confirmada"), CB("Classificacao da evidencia")],
    [C("Nilo Barbuda Souto"),
     C("Prefeito Municipal de Jequitinhonha/MG (mandato 2025-2028, PDT n. 12, "
       "eleito em 06/10/2024 com 59,87% dos votos validos) e PRESIDENTE da "
       "Diretoria Executiva 2025/2026 do CIMVAJER - Consorcio Intermunicipal "
       "Multifinalitario do Vale do Jequitinhonha e Regiao."),
     C("FATO COMPROVADO")],
    [C("Ana Maria Moreira Souto"),
     C("Esposa do Prefeito Nilo Souto. Citada como mae de Fernando Moreira "
       "Souto em comunicados oficiais e materias jornalisticas."),
     C("FATO COMPROVADO (vinculo familiar publico; sem cargo publico "
       "localizado).")],
    [C("Fernando Moreira Souto"),
     C("Filho do Prefeito Nilo Souto. Veterinario, 36 anos, casado, dois "
       "filhos. Faleceu em 04/05/2026 em queda de aeronave EMB-721C em Belo "
       "Horizonte (luto oficial decretado pelo municipio)."),
     C("FATO COMPROVADO. NAO MAIS ATIVO INVESTIGATIVAMENTE em razao do "
       "falecimento recente.")],
    [C("Henrique Ramos de Sousa"),
     C("Secretario Municipal de Saude de Jequitinhonha/MG (telefone "
       "institucional (33) 3741-1288, e-mail saude@jequitinhonha.mg.gov.br, "
       "sede Rua Sao Pedro n. 59, Vaticano)."),
     C("INDICIO FORTE (registro institucional em portal municipal). "
       "Ato de nomeacao e atribuicoes formais NAO LOCALIZADOS.")],
    [C("Barbara Dias Brito"),
     C("Indicada pelo usuario como medica e como esposa do Secretario de "
       "Saude Henrique. NAO LOCALIZADA em CRM/MG publico, CNES, Diario "
       "Oficial dos Municipios Mineiros (AMM), Portal da Transparencia, "
       "TSE ou jornais consultados."),
     C("INFORMACAO INICIAL PENDENTE DE CONFIRMACAO DOCUMENTAL.")],
    [C("Julimara Ramos Brito"),
     C("Mencionada pelo usuario como agente publica. NAO LOCALIZADA em "
       "fontes publicas consultadas. Observa-se que o sobrenome 'Ramos' "
       "coincide com o do Secretario Henrique Ramos de Sousa e o sobrenome "
       "'Brito' coincide com o atribuido a Barbara Dias Brito (hipotese "
       "investigativa de parentesco a ser confirmada)."),
     C("INFORMACAO INICIAL PENDENTE DE CONFIRMACAO DOCUMENTAL.")],
    [C("Marco Antonio Moreira"),
     C("Indicado pelo usuario como casado com Julimara Ramos Brito. NAO "
       "LOCALIZADO em fontes publicas. Observa-se que o sobrenome 'Moreira' "
       "coincide com o materno do filho do prefeito (Fernando Moreira "
       "Souto) e com a esposa do prefeito (Ana Maria Moreira Souto). "
       "Hipotese investigativa: possivel parentesco com nucleo familiar "
       "do prefeito - exige confirmacao."),
     C("INFORMACAO INICIAL PENDENTE DE CONFIRMACAO DOCUMENTAL.")],
    [C("Laura Botelho Antunes"),
     C("Mencionada pelo usuario como tendo familiares (irmao, marido) na "
       "prefeitura. NAO LOCALIZADA em fontes publicas. Observa-se que o "
       "principal opositor de Nilo Souto nas eleicoes de 2024 foi Roberto "
       "Botelho (PSDB, 39,22%) - coincidencia de sobrenome a ser apurada."),
     C("INFORMACAO INICIAL PENDENTE DE CONFIRMACAO DOCUMENTAL.")],
]
story.append(tabela(resumo_pessoas,
                   col_widths=[3.5 * cm, 9 * cm, 3.5 * cm],
                   font_size=8))

story.append(P("1.2 Consorcios publicos relevantes", H2))
story.append(P(
    "Jequitinhonha/MG aparece, em fontes publicas, como integrante de "
    "<b>pelo menos dois consorcios intermunicipais</b>, ambos com pontos "
    "de atencao para o controle externo:", BODY))

resumo_consorcios = [
    [CB("Consorcio"), CB("Posicao de Jequitinhonha"), CB("Pontos de atencao")],
    [C("CIMVAJER - Consorcio Intermunicipal Multifinalitario do Vale do "
       "Jequitinhonha e Regiao"),
     C("PREFEITO NILO BARBUDA SOUTO PRESIDE a Diretoria Executiva "
       "2025/2026 (posse em 03/01/2025). Demais: Ideuvan de Souza Avelar "
       "(Felisburgo, vice); Adimildon Antunes (Rio do Prado, financeiro); "
       "Irone Bento Dias de Oliveira (Mata Verde, patrimonio); Candido "
       "Ferraz Alves (Ponto dos Volantes, secretario do conselho)."),
     C("Acumulo de poder politico-decisorio do mesmo agente (Prefeito + "
       "Presidente do consorcio); riscos de conflito de interesse, "
       "centralizacao de contratacao e ausencia de segregacao de funcoes. "
       "Exige levantamento de contratos do consorcio.")],
    [C("CIMBAJE - Consorcio Intermunicipal Multifinalitario do Baixo "
       "Jequitinhonha"),
     C("Municipio integrante (16 municipios). Presidencia 2025/2026 e do "
       "Prefeito de Pedra Azul, Marcio Ferreira Souto. Secretario "
       "executivo: Aureliomarks Matos de Oliveira. Sede em Jacinto/MG, "
       "CNPJ 07.306.549/0001-58."),
     C("Consorcio teve LICITACAO SUSPENSA PELO TCE-MG (Denuncia "
       "n. 1.181.348, fornecimento de uniformes escolares, decisao da "
       "Primeira Camara em 10/12). Exige cruzamento dos contratos com a "
       "Prefeitura de Jequitinhonha.")],
    [C("CIM Jequitinhonha (Consorcio Integrado Multifinalitario do Vale do "
       "Jequitinhonha)"),
     C("Sede em Diamantina/MG. Foram localizados 226 processos "
       "licitatorios. Verificar formalmente se Jequitinhonha/MG e ente "
       "consorciado."),
     C("Pregao Eletronico n. 52/2025 (registro de precos para servicos de "
       "engenharia) SUSPENSO PELO TCE-MG. Citado entre 9 consorcios "
       "mineiros com licitacoes suspensas que somam mais de R$ 2 bilhoes "
       "(reportagem do Diario do Comercio).")],
]
story.append(tabela(resumo_consorcios,
                   col_widths=[4 * cm, 7 * cm, 5 * cm],
                   font_size=8))

story.append(P("1.3 Hipoteses investigativas prioritarias", H2))
story.append(P(
    "1. <b>Hipotese de conflito de interesse familiar na Secretaria de Saude</b> "
    "(Achado n. 5): se confirmado documentalmente que a medica Barbara Dias "
    "Brito e esposa do Secretario Municipal de Saude Henrique Ramos de Sousa, "
    "<b>e</b> que ela presta servicos remunerados ao Municipio diretamente ou "
    "via consorcio (CIMBAJE, CIMVAJER ou outro) - havera risco juridico "
    "relevante de violacao a impessoalidade (CF/88, art. 37, caput), conflito "
    "de interesse (Lei 12.813/2013 por analogia, Decreto 10.889/2021, "
    "principio da moralidade), e potencial enquadramento em improbidade "
    "administrativa (Lei 8.429/1992, art. 11) caso o Secretario detenha "
    "poder de gestao, fiscalizacao, atesto ou autorizacao sobre o contrato.", BODY))
story.append(P(
    "2. <b>Acumulo Prefeito + Presidente de Consorcio</b> (Achado n. 1): "
    "Nilo Barbuda Souto exerce simultaneamente o cargo de Prefeito de "
    "Jequitinhonha (ordenador de despesa municipal) e a presidencia do "
    "CIMVAJER (decisor das contratacoes do consorcio). Por si so, NAO E "
    "irregularidade - o art. 8 da Lei 11.107/2005 admite presidencia "
    "rotativa entre chefes de Executivo. Mas exige rigorosa segregacao de "
    "funcoes e fiscalizacao independente. Risco: fornecedores comuns, "
    "fracionamento entre os dois entes, blindagem de contratacoes via "
    "consorcio.", BODY))
story.append(P(
    "3. <b>Licitacoes suspensas pelo TCE-MG envolvendo consorcios da "
    "regiao</b> (Achado n. 2): CIMBAJE (uniformes escolares) e CIM "
    "Jequitinhonha (engenharia) tiveram processos suspensos por decisao "
    "do TCE-MG em 2024/2025. Ainda que a presidencia desses consorcios "
    "nao seja exercida por Nilo, Jequitinhonha/MG figura como ente "
    "consorciado (CIMBAJE) e pode ter pago contratos de adesao. Necessario "
    "auditar repasses do Municipio.", BODY))
story.append(P(
    "4. <b>Coincidencias onomasticas sugestivas</b> (Achado n. 3): "
    "sobrenomes 'Ramos' (Henrique Ramos / Julimara Ramos Brito), 'Brito' "
    "(Barbara Dias Brito / Julimara Ramos Brito), 'Moreira' (Ana Maria "
    "Moreira Souto / Fernando Moreira Souto / Marco Antonio Moreira) e "
    "'Botelho' (Roberto Botelho - opositor eleitoral / Laura Botelho "
    "Antunes - indicada como agente publica) indicam <b>possiveis "
    "nucleos familiares dentro da maquina publica</b>, hipoteses que "
    "exigem confirmacao por certidoes de casamento, declaracoes de "
    "imposto de renda publicas (TSE), atos de nomeacao e/ou pedidos "
    "de LAI.", BODY))

story.append(P("1.4 Limitacoes da pesquisa", H2))
story.append(P(
    "Esta pesquisa foi realizada em ambiente remoto (cloud) com acesso "
    "limitado a fontes publicas abertas. O dominio jequitinhonha.mg.gov.br "
    "retornou erros HTTP 403/405 a diversas tentativas automatizadas, o que "
    "<b>nao impede o acesso por navegacao manual</b>. As pesquisas "
    "estruturadas em CRM/MG, CNES, sistema PJe-TJMG, sistema do TCE-MG "
    "(e-Consulta), PNCP, TSE-DivulgaCandContas e Diario Oficial dos "
    "Municipios Mineiros NAO foram esgotadas. Os achados abaixo devem ser "
    "lidos como ponto de partida para diligencias adicionais.", BODY))
story.append(PageBreak())


# =========== 2. METODOLOGIA ===========
story.append(P("2. Metodologia", H1))
story.append(P(
    "A presente investigacao adota os seguintes parametros metodologicos, "
    "alinhados a praticas correntes de OSINT (Open Source Intelligence) "
    "aplicadas a integridade publica:", BODY))

story.append(P("2.1 Fontes consultadas (consulta efetiva)", H2))
fontes_consultadas = [
    [CB("Fonte"), CB("URL / Identificacao"), CB("Status da consulta")],
    [C("CNN Brasil - resultado eleicoes 2024"),
     C("cnnbrasil.com.br/eleicoes/nilo-souto-eleito-jequitinhonha-mg"),
     C("Consultada")],
    [C("O Tempo - perfil eleitoral TSE"),
     C("otempo.com.br/eleicoes/2024/candidatos/.../nilo-souto-12"),
     C("Consultada")],
    [C("CIMVAJER - Diretoria 2025/2026"),
     C("cimvajer.mg.gov.br/pagina/diretoria-excutiva-20252026"),
     C("Indexada (acesso direto retornou 403)")],
    [C("Prefeitura Municipal de Jequitinhonha/MG - Secretarias"),
     C("jequitinhonha.mg.gov.br/secretarias/"),
     C("Indexada (acesso direto retornou 403)")],
    [C("CISAJE - institucional"),
     C("cisaje.mg.gov.br"),
     C("Consultada")],
    [C("CIM Jequitinhonha - licitacoes"),
     C("cimjequitinhonha.mg.gov.br/licitacoes_filtro.php"),
     C("Consultada (226 processos identificados)")],
    [C("Portal da Transparencia da Uniao - Jequitinhonha/MG"),
     C("portaldatransparencia.gov.br/localidades/3135803-jequitinhonha"),
     C("Identificada")],
    [C("Alerta Licitacao - Jequitinhonha/MG"),
     C("alertalicitacao.com.br/!municipios/3135803"),
     C("Consultada (2 editais PNCP localizados)")],
    [C("Diario do Comercio - Suspensao TCE-MG"),
     C("diariodocomercio.com.br/legislacao/tce-mg-suspende-licitacoes-"
       "consorcios-publicos/"),
     C("Consultada")],
    [C("COSECS-MG - perfil CIMBAJE"),
     C("cosecsmg.org.br/consorcio/cimbaje/35"),
     C("Indexada")],
    [C("Materias jornalisticas - acidente aereo BH 04/05/2026"),
     C("em.com.br, otempo.com.br, correiobraziliense.com.br, "
       "noticiasaominuto.com.br, acessa.com, portaldeprefeitura.com.br"),
     C("Consultadas")],
    [C("Gustavo Santana Fotografias - registro publico Nilo + Ana Maria"),
     C("gustavosantana.com.br/fotos/.../891"),
     C("Consultada")],
]
story.append(tabela(fontes_consultadas,
                   col_widths=[4 * cm, 8.5 * cm, 3.5 * cm],
                   font_size=8))

story.append(P("2.2 Criterios de evidencia adotados", H2))
criterios = [
    [CB("Classificacao"), CB("Definicao operacional")],
    [C("FATO COMPROVADO"),
     C("Documento oficial, diario oficial, portal publico, contrato, "
       "empenho, pagamento, ata, decisao do TCE ou base oficial.")],
    [C("INDICIO FORTE"),
     C("Multiplas fontes independentes apontam a mesma conexao.")],
    [C("INDICIO MEDIO"),
     C("Uma fonte publica relevante aponta a conexao, mas falta "
       "confirmacao complementar.")],
    [C("HIPOTESE INVESTIGATIVA"),
     C("Padrao suspeito, coincidencia relevante (onomastica, endereco, "
       "telefone, contador, representante, periodo de constituicao) "
       "ou correlacao que demanda documentos adicionais.")],
    [C("INFORMACAO INICIAL PENDENTE"),
     C("Informacao apresentada pelo usuario que ainda nao foi confirmada "
       "documentalmente.")],
    [C("NAO LOCALIZADO"),
     C("Informacao procurada nas fontes consultadas e nao encontrada.")],
]
story.append(tabela(criterios,
                   col_widths=[4 * cm, 12 * cm], font_size=8.5))

story.append(P("2.3 Limites legais e eticos", H2))
story.append(P(
    "(a) Nao foram utilizados vazamentos, invasoes, acessos privilegiados "
    "ou bases de dados privadas; (b) CPF, telefone pessoal e endereco "
    "residencial foram preservados, exceto quando expressamente publicos "
    "em CNPJ, contrato ou edital; (c) menores de idade nao sao "
    "nominalmente investigados; (d) o luto recente da familia do Prefeito "
    "(falecimento de Fernando Moreira Souto em 04/05/2026) e respeitado - "
    "nao se atribui ao falecido qualquer responsabilidade administrativa "
    "ou criminal; (e) coincidencias onomasticas sao tratadas como hipotese "
    "e nao como prova; (f) a expressao 'empresa laranja' nao e utilizada - "
    "preferimos 'possivel empresa interposta', sempre como hipotese "
    "investigativa a confirmar; (g) este documento nao se presta a "
    "intimidacao, persecucao moral ou exposicao indevida.", BODY))
story.append(PageBreak())


# =========== 3. ESCOPO ===========
story.append(P("3. Escopo", H1))
story.append(P(
    "Foram inseridas no escopo da investigacao preliminar as seguintes "
    "estruturas administrativas e juridicas:", BODY))

escopo = [
    [CB("Esfera"), CB("Itens dentro do escopo"), CB("Status na pesquisa")],
    [C("Prefeitura"),
     C("Gabinete; Secretaria Municipal de Saude; Secretaria de "
       "Administracao/Financas; demais secretarias citadas no portal "
       "oficial; controladoria; procuradoria; setor de licitacoes."),
     C("Identificado parcialmente; nomeacoes de equipe nao localizadas em "
       "diario oficial automatizado.")],
    [C("Camara Municipal"),
     C("Mesa diretora, vereadores, requerimentos, indicacoes, comissoes "
       "permanentes, denuncias, atas, CPIs em andamento."),
     C("Portal indexado; conteudo nao acessivel via fetch automatizado.")],
    [C("Consorcios"),
     C("CIMVAJER (presidido por Nilo); CIMBAJE (Jequitinhonha integrante); "
       "CIM Jequitinhonha (verificar participacao); CIS-EVMJ; CISAJE "
       "(nao parece incluir Jequitinhonha); CISMEJE (nao inclui)."),
     C("Identificacao concluida; contratos individuais pendentes.")],
    [C("Periodo"),
     C("Janeiro/2021 a maio/2026 (mandato anterior de Nilo + mandato "
       "atual); retroacao admitida quando vinculo for anterior."),
     C("Coberto parcialmente em 2024-2026 pelas fontes consultadas.")],
    [C("Objetos sensiveis"),
     C("Saude (foco prioritario); obras; transporte escolar; combustiveis; "
       "medicamentos; locacoes; consultorias juridicas e contabeis; "
       "eventos e publicidade."),
     C("Saude e obras com indicios; demais objetos pendentes de pesquisa "
       "documental especifica.")],
]
story.append(tabela(escopo, col_widths=[3 * cm, 9 * cm, 4 * cm], font_size=8.5))
story.append(PageBreak())


# =========== 4. NUCLEO POLITICO-ADMINISTRATIVO ===========
story.append(P("4. Nucleo politico-administrativo identificado", H1))
nucleo = [
    [CB("Nome"), CB("Cargo / Funcao"), CB("Periodo"), CB("Ato"),
     CB("Vinculos relevantes"), CB("Fonte"), CB("Risco")],
    [C("Nilo Barbuda Souto"),
     C("Prefeito Municipal; Presidente do CIMVAJER 2025/2026"),
     C("2025-2028 (atual); historico anterior a confirmar"),
     C("Diploma TSE 2024; ato de posse municipal; ata de posse CIMVAJER "
       "(03/01/2025)"),
     C("Esposa: Ana Maria Moreira Souto. Filho falecido: Fernando Moreira "
       "Souto (04/05/2026). Outros filhos: a confirmar."),
     C("CNN Brasil; O Tempo; CIMVAJER (cimvajer.mg.gov.br)"),
     C("Alto - acumulo de poder")],
    [C("Ze Rolinha"),
     C("Vice-Prefeito"),
     C("2025-2028"),
     C("Diploma TSE 2024"),
     C("Filiacao PT; chapa com PDT/PT/PP/PODE/PSB/SOLIDARIEDADE/PRD"),
     C("O Tempo (perfil eleitoral)"),
     C("A apurar")],
    [C("Henrique Ramos de Sousa"),
     C("Secretario Municipal de Saude"),
     C("Em exercicio em 2025/2026; data exata a confirmar"),
     C("Portaria de nomeacao - NAO LOCALIZADA"),
     C("Indicado pelo usuario como casado com Barbara Dias Brito - "
       "pendente de confirmacao documental"),
     C("Portal da Prefeitura (infosaude.com.br/cnes/176551)"),
     C("Alto - hipotese de conflito de interesse")],
    [C("Ana Maria Moreira Souto"),
     C("Primeira-dama. Sem cargo publico localizado."),
     C("Atual"),
     C("---"),
     C("Esposa de Nilo. Mae de Fernando."),
     C("Reportagens jornalisticas; foto publica (gustavosantana.com.br)"),
     C("Baixo enquanto nao houver cargo/contrato")],
    [C("Fernando Moreira Souto"),
     C("Filho do prefeito - veterinario - SEM CARGO PUBLICO localizado"),
     C("Faleceu em 04/05/2026"),
     C("---"),
     C("36 anos, casado, dois filhos."),
     C("Estado de Minas; O Tempo; Pleno News; Itatiaia"),
     C("Encerrado - nao mais ativo investigativamente")],
    [C("Barbara Dias Brito"),
     C("Indicada como medica"),
     C("Indeterminado"),
     C("---"),
     C("Indicada como esposa do Secretario Henrique. NAO LOCALIZADA em "
       "fontes publicas consultadas (Escavador, CRM/MG, CNES, DOM-AMM)."),
     C("Informacao inicial do usuario"),
     C("Pendente - vide Achado 5")],
    [C("Julimara Ramos Brito"),
     C("Indicada como agente publica"),
     C("Indeterminado"),
     C("---"),
     C("Sobrenomes coincidem com Henrique Ramos e Barbara Dias Brito."),
     C("Informacao inicial do usuario"),
     C("Pendente")],
    [C("Marco Antonio Moreira"),
     C("Indicado como casado com Julimara"),
     C("Indeterminado"),
     C("---"),
     C("Sobrenome coincide com Ana Maria Moreira Souto."),
     C("Informacao inicial do usuario"),
     C("Pendente")],
    [C("Laura Botelho Antunes"),
     C("Indicada como agente publica"),
     C("Indeterminado"),
     C("---"),
     C("Sobrenome 'Botelho' coincide com o de Roberto Botelho (PSDB), "
       "principal opositor do prefeito Nilo nas eleicoes 2024 - "
       "coincidencia a investigar."),
     C("Informacao inicial do usuario"),
     C("Pendente")],
]
story.append(tabela(nucleo,
                   col_widths=[2.5 * cm, 2.3 * cm, 1.8 * cm, 1.7 * cm,
                               3.5 * cm, 2.5 * cm, 2 * cm],
                   font_size=7.5))
story.append(PageBreak())


# =========== 5. SETOR DE LICITACOES ===========
story.append(P("5. Setor de Licitacoes, contratos e equipes tecnicas", H1))
story.append(P(
    "Foi possivel localizar a existencia de 23 processos licitatorios em "
    "2025 e 55 em 2024 no portal da Prefeitura Municipal de Jequitinhonha, "
    "alem de 226 processos no CIM Jequitinhonha. No entanto, a relacao "
    "individual de <b>pregoeiros, agentes de contratacao, equipes de apoio, "
    "fiscais e gestores de contratos</b> nao foi acessivel via meios "
    "automatizados de coleta. Esta lacuna esta entre as prioridades para "
    "diligencia via Lei de Acesso a Informacao (vide Modulo 19).", BODY))

setor_licit = [
    [CB("Funcao"), CB("Pessoa identificada"), CB("Fonte"), CB("Risco")],
    [C("Ordenador de despesa municipal"),
     C("Nilo Barbuda Souto (Prefeito)"),
     C("Decorrente do cargo (LC 101/2000)"),
     C("Padrao - acumulo com presidencia do CIMVAJER potencializa risco")],
    [C("Ordenador de despesa do CIMVAJER"),
     C("Nilo Barbuda Souto (Presidente do consorcio)"),
     C("Ata de posse 03/01/2025"),
     C("Alto - sobreposicao com cargo de Prefeito")],
    [C("Ordenador de despesa da Saude"),
     C("A confirmar (potencialmente Henrique Ramos de Sousa, conforme "
       "delegacao - exige verificacao em decreto/portaria)"),
     C("Pendente"),
     C("Alto - se Henrique tiver delegacao + conflito familiar")],
    [C("Pregoeiros municipais"),
     C("NAO LOCALIZADOS por nome individual"),
     C("Pendente - solicitar via LAI"),
     C("Indeterminado")],
    [C("Agentes de contratacao (Lei 14.133/21)"),
     C("NAO LOCALIZADOS"),
     C("Pendente - LAI"),
     C("Indeterminado")],
    [C("Procurador / Assessor juridico"),
     C("NAO LOCALIZADO por nome"),
     C("Pendente - LAI"),
     C("Indeterminado - pareceres juridicos sao centrais para apuracao")],
    [C("Controlador interno"),
     C("NAO LOCALIZADO por nome"),
     C("Pendente - LAI"),
     C("Indeterminado")],
]
story.append(tabela(setor_licit,
                   col_widths=[4 * cm, 4.5 * cm, 4 * cm, 4 * cm],
                   font_size=8))
story.append(PageBreak())


# =========== 6. CONSORCIOS PUBLICOS ===========
story.append(P("6. Consorcios publicos com participacao de Jequitinhonha/MG",
              H1))

story.append(P("6.1 CIMVAJER", H2))
cimvajer = [
    [CB("Item"), CB("Conteudo")],
    [C("Nome completo"),
     C("Consorcio Intermunicipal Multifinalitario do Vale do Jequitinhonha "
       "e Regiao")],
    [C("Sigla"), C("CIMVAJER")],
    [C("CNPJ"), C("NAO LOCALIZADO em pesquisas automatizadas (publicacoes "
                 "indicam dominio cimvajer.mg.gov.br)")],
    [C("Sede"), C("A confirmar (provavel em Jequitinhonha/MG, sede do "
                 "presidente)")],
    [C("Diretoria 2025/2026 (posse 03/01/2025)"),
     C("Presidente: Nilo Barbuda Souto (Jequitinhonha)<br/>"
       "Vice-Presidente: Ideuvan de Souza Avelar (Felisburgo)<br/>"
       "Diretor Financeiro: Adimildon Antunes (Rio do Prado)<br/>"
       "Diretora de Patrimonio: Irone Bento Dias de Oliveira (Mata Verde)<br/>"
       "Secretario do Conselho: Candido Ferraz Alves (Ponto dos Volantes)")],
    [C("Municipios consorciados"),
     C("A levantar pela ata de criacao e protocolo de intencoes (NAO "
       "LOCALIZADO em meio automatizado)")],
    [C("Atos publicados"),
     C("Pagina cimvajer.mg.gov.br/pagina/diretoria-excutiva-20252026 "
       "(indexada em buscadores; fetch direto retornou 403)")],
    [C("Contratos / licitacoes do CIMVAJER"),
     C("NAO LEVANTADOS NESTE RELATORIO. Prioridade para diligencia LAI.")],
]
story.append(tabela(cimvajer, col_widths=[4.5 * cm, 11.5 * cm], font_size=8.5))

story.append(P("6.2 CIMBAJE", H2))
cimbaje = [
    [CB("Item"), CB("Conteudo")],
    [C("Nome completo"),
     C("Consorcio Intermunicipal Multifinalitario do Baixo Jequitinhonha")],
    [C("Sigla"), C("CIMBAJE (anterior: CISBAJAS, transformado em 2014)")],
    [C("CNPJ"), C("07.306.549/0001-58")],
    [C("Sede"),
     C("Rua Prefeito Estevao Melo, n. 02, Nossa Senhora das Gracas, "
       "Jacinto/MG, CEP 39.930-000")],
    [C("Telefone / e-mail"),
     C("(33) 3723-1270; cimbaje@cimbaje.mg.gov.br / "
       "executivo@cimbaje.mg.gov.br")],
    [C("Presidencia 2025/2026"),
     C("Marcio Ferreira Souto (Prefeito de Pedra Azul/MG) - <b>NAO E "
       "NILO</b>")],
    [C("Secretario Executivo"), C("Aureliomarks Matos de Oliveira")],
    [C("Municipios consorciados (16)"),
     C("Bandeira, Cachoeira de Pajeu, Capim Branco, Divisopolis, Felisburgo, "
       "Jacinto, <b>Jequitinhonha</b>, Joaima, Jordania, Medina, "
       "Palmopolis, Pedra Azul, Rio do Pardo, Rubim, Salto da Divisa, "
       "Santa Maria do Salto")],
    [C("Ponto de atencao"),
     C("Denuncia TCE-MG n. 1.181.348 - Primeira Camara em 10/12 - "
       "<b>SUSPENDEU LICITACAO</b> de uniformes escolares destinados aos "
       "municipios consorciados. Necessario verificar se Jequitinhonha "
       "aderiu a ata e fez pagamentos.")],
]
story.append(tabela(cimbaje, col_widths=[4.5 * cm, 11.5 * cm], font_size=8.5))

story.append(P("6.3 CIM Jequitinhonha", H2))
cim_jeq = [
    [CB("Item"), CB("Conteudo")],
    [C("Nome completo"),
     C("Consorcio Integrado Multifinalitario do Vale do Jequitinhonha")],
    [C("Sigla"), C("CIM Jequitinhonha")],
    [C("Sede"),
     C("Rua Zeca Bruno, 131, Bairro Cazuza, Diamantina/MG, CEP 39100-000")],
    [C("Telefone / e-mail"),
     C("(38) 99990-1120; cimjequitinhonha.oficial@gmail.com")],
    [C("Site"), C("cimjequitinhonha.cidadesmg.com.br")],
    [C("Volume processual"),
     C("226 processos licitatorios identificados, com pregoes eletronicos, "
       "cotacoes eletronicas, concorrencia, registro de precos, "
       "credenciamento e dispensas.")],
    [C("Objetos recorrentes"),
     C("Infraestrutura tecnologica/internet; pavimentacao asfaltica; "
       "mobiliario educacional; medicamentos e materiais hospitalares; "
       "engenharia de baixa complexidade.")],
    [C("Ponto de atencao"),
     C("Pregao Eletronico n. 52/2025 (registro de precos para servicos "
       "comuns de engenharia) <b>SUSPENSO PELO TCE-MG</b>. Citado entre 9 "
       "consorcios mineiros com licitacoes suspensas que somam mais de "
       "R$ 2 bilhoes. Adesoes interestaduais identificadas - exemplo: "
       "Saquarema/RJ aderiu a Ata de Registro de Precos 065/2024 do "
       "Pregao Eletronico 033/2024.")],
    [C("Posicao de Jequitinhonha"),
     C("A confirmar formalmente (Diamantina nao se sobrepoe a Jequitinhonha "
       "geograficamente; o consorcio pode incluir o municipio mesmo assim).")],
]
story.append(tabela(cim_jeq, col_widths=[4.5 * cm, 11.5 * cm], font_size=8.5))

story.append(P("6.4 CISAJE, CIS-EVMJ e CISMEJE", H2))
story.append(P(
    "<b>CISAJE</b> (Consorcio Intermunicipal de Saude do Vale do "
    "Jequitinhonha): 23 municipios, sede em Diamantina/MG. <b>Jequitinhonha/MG "
    "NAO consta</b> entre os listados (Alvorada de Minas, Aricanduva, "
    "Capelinha, Carbonita, Chapada do Norte, Coluna, Congonhas do Norte, "
    "Couto de Magalhaes de Minas, Datas, Diamantina, Felicio dos Santos, "
    "Gouveia, Itamarandiba, Jose Goncalves, Leme do Prado, Minas Novas, "
    "Presidente Kubitschek, Santo Antonio do Itambe, Sao Goncalo do Rio "
    "Preto, Senador Modestino Goncalves, Serro, Serra Azul de Minas, "
    "Veredinha). <i>Confirmar mesmo assim por documento oficial.</i>", BODY))
story.append(P(
    "<b>CIS/EVMJ</b> (Consorcio Intermunicipal de Saude Entre os Vales do "
    "Mucuri e Jequitinhonha): sede em Teofilo Otoni/MG (CNPJ "
    "01.014.332/0001-98). Municipios consorciados nao incluem Jequitinhonha "
    "(integra principalmente municipios do Vale do Mucuri). <i>Confirmar.</i>",
    BODY))
story.append(P(
    "<b>CISMEJE</b> (Consorcio Intermunicipal de Saude do Medio "
    "Jequitinhonha): 10 municipios (Aracuai, Berilo, Comercinho, Coronel "
    "Murta, Itinga, Itaobim, Francisco Badaro, Jenipapo de Minas, Medina, "
    "Virgem da Lapa). <b>Jequitinhonha NAO consta</b>. Transformado de "
    "associacao privada em consorcio de direito publico em 15/08/2023.",
    BODY))
story.append(PageBreak())


# =========== 7. ANALISE: NILO + CONSORCIOS ===========
story.append(P("7. Analise especifica: Nilo Barbuda Souto e os consorcios "
              "publicos - foco CIMVAJER", H1))
story.append(P(
    "Esta secao responde, com rigor probatorio, as perguntas obrigatorias "
    "do Modulo 8 do briefing:", BODY))

p_nilo = [
    [CB("Pergunta"), CB("Resposta documentada"), CB("Classificacao")],
    [C("Quais consorcios sao presididos por Nilo?"),
     C("CIMVAJER - Consorcio Intermunicipal Multifinalitario do Vale do "
       "Jequitinhonha e Regiao. NAO foi localizado evidencia de presidencia "
       "do CIMBAJE (cujo presidente 2025/2026 e Marcio Ferreira Souto, "
       "Prefeito de Pedra Azul)."),
     C("FATO COMPROVADO")],
    [C("Quais documentos confirmam?"),
     C("Pagina oficial cimvajer.mg.gov.br/pagina/diretoria-excutiva-20252026 "
       "(indexada em buscadores), com posse em 03/01/2025."),
     C("FATO COMPROVADO")],
    [C("Desde quando preside?"),
     C("03/01/2025 (mandato 2025/2026). Eventual presidencia anterior nao "
       "foi confirmada."),
     C("FATO COMPROVADO (mandato atual)")],
    [C("Quais poderes possui?"),
     C("Como Presidente do consorcio: representacao judicial e extrajudicial; "
       "ordenacao de despesa; assinatura de contratos, convenios e atos "
       "administrativos; convocacao de assembleias; expedicao de resolucoes; "
       "nomeacao de funcoes (conforme estatuto). <i>Estatuto especifico do "
       "CIMVAJER nao foi acessado nesta investigacao.</i>"),
     C("INDICIO FORTE (forma juridica padrao Lei 11.107/2005)")],
    [C("Quais contratos / fornecedores foram contratados pelo CIMVAJER em "
       "sua gestao?"),
     C("NAO LEVANTADOS NESTE RELATORIO. Prioridade para LAI."),
     C("PENDENTE")],
    [C("Ha fornecedores tambem contratados pela Prefeitura?"),
     C("NAO IDENTIFICADO ainda - sobreposicao a cruzar com PNCP."),
     C("PENDENTE")],
    [C("Ha pessoas ligadas ao governo municipal contratadas via CIMVAJER?"),
     C("NAO IDENTIFICADO - exige cruzamento com folha de pagamento, "
       "credenciamentos e atos de nomeacao do consorcio."),
     C("PENDENTE")],
    [C("Ha relacao com Barbara Dias Brito?"),
     C("NAO IDENTIFICADA - exige verificacao nos atos do CIMVAJER e "
       "credenciamentos medicos."),
     C("PENDENTE")],
    [C("Risco de conflito, centralizacao ou desvio de finalidade?"),
     C("Acumulo de cargos politico-administrativos (Prefeito + Presidente "
       "do consorcio) NAO E irregularidade per se (Lei 11.107/2005 admite "
       "rotatividade). Entretanto, demanda: (i) segregacao formal de "
       "funcoes; (ii) parecer juridico nas contratacoes em que o municipio "
       "seja contratante e beneficiario simultaneo; (iii) declaracoes de "
       "impedimento quando aplicavel; (iv) auditoria externa periodica."),
     C("HIPOTESE INVESTIGATIVA - risco MEDIO-ALTO")],
]
story.append(tabela(p_nilo,
                   col_widths=[4.5 * cm, 8.5 * cm, 3 * cm],
                   font_size=8))
story.append(PageBreak())


# =========== 8. ANALISE HENRIQUE + BARBARA ===========
story.append(P("8. Analise especifica: Secretario de Saude Henrique Ramos "
              "de Sousa e a medica Barbara Dias Brito - hipotese de "
              "conflito de interesse", H1))
story.append(P(
    "Esta secao responde, item a item, as 39 perguntas obrigatorias do "
    "Modulo 5 do briefing. Para cada pergunta, e fornecida a melhor "
    "resposta possivel a partir das fontes consultadas; quando nao houver "
    "elementos suficientes, a resposta e explicitamente 'NAO LOCALIZADO' "
    "ou 'PENDENTE DE CONFIRMACAO'.", BODY))

henrique = [
    [CB("Nº"), CB("Pergunta"), CB("Resposta"), CB("Classificacao")],
    [C("1"), C("Nome completo de Henrique"),
     C("Henrique Ramos de Sousa"),
     C("INDICIO FORTE (portal institucional)")],
    [C("2"), C("Cargo formal"),
     C("Secretario Municipal de Saude de Jequitinhonha/MG"),
     C("INDICIO FORTE")],
    [C("3"), C("Desde quando ocupa o cargo"),
     C("NAO LOCALIZADO (provavel inicio em 01/01/2025 com a posse do novo "
       "prefeito, a confirmar)"),
     C("PENDENTE")],
    [C("4"), C("Ato de nomeacao"),
     C("NAO LOCALIZADO em pesquisa automatizada do Diario Oficial dos "
       "Municipios Mineiros"),
     C("PENDENTE - LAI")],
    [C("5"), C("Atribuicoes formais"),
     C("Por analogia a Lei Organica Municipal padrao: gestao da politica "
       "municipal de saude, representacao da Secretaria, expedicao de "
       "ordens de servico, supervisao de equipes, etc. <i>Documento "
       "especifico nao localizado.</i>"),
     C("INDICIO MEDIO")],
    [C("6"), C("E ordenador de despesa?"),
     C("PENDENTE - depende de decreto de delegacao especifica"),
     C("PENDENTE")],
    [C("7"), C("E gestor de contratos?"),
     C("PENDENTE - depende de portaria de designacao por contrato"),
     C("PENDENTE")],
    [C("8"), C("E fiscal de contratos?"),
     C("PENDENTE - geralmente nao acumula com gestao; mas exige verificacao"),
     C("PENDENTE")],
    [C("9"), C("Assina documentos da Secretaria?"),
     C("Presumivel pelo cargo. Falta verificar documentos especificos."),
     C("INDICIO MEDIO")],
    [C("10"),
     C("Assina contratos, autorizacoes, liquidacoes, ordens de servico?"),
     C("PENDENTE - exige acesso aos contratos publicados"),
     C("PENDENTE")],
    [C("11"), C("Representa o municipio perante consorcios de saude?"),
     C("PENDENTE - usualmente esta funcao e desempenhada pelo Secretario "
       "de Saude nas assembleias do consorcio"),
     C("HIPOTESE INVESTIGATIVA (alta plausibilidade)")],
    [C("12"),
     C("Participa da definicao de prestadores, escalas, credenciamentos, "
       "pagamentos?"),
     C("PENDENTE - estrutura tipica da gestao municipal de saude"),
     C("HIPOTESE INVESTIGATIVA")],
    [C("13"), C("Barbara possui vinculo com o municipio?"),
     C("NAO LOCALIZADO em pesquisa automatizada"),
     C("INFORMACAO INICIAL PENDENTE")],
    [C("14"), C("Barbara possui contrato direto com Jequitinhonha?"),
     C("NAO LOCALIZADO"),
     C("PENDENTE")],
    [C("15"), C("Barbara recebe ou recebeu pagamentos diretos do municipio?"),
     C("NAO LOCALIZADO no Portal da Transparencia da Uniao"),
     C("PENDENTE - verificar Portal de Transparencia Municipal")],
    [C("16"), C("Barbara possui vinculo com consorcios dos quais "
                "Jequitinhonha participa?"),
     C("NAO LOCALIZADO. Os consorcios relevantes (CIMVAJER, CIMBAJE, CIM "
       "Jequitinhonha) nao expoem credenciamentos em seus portais "
       "indexados."),
     C("PENDENTE")],
    [C("17"), C("Qual consorcio?"),
     C("Indeterminado"),
     C("PENDENTE")],
    [C("18"), C("Qual contrato, credenciamento ou vinculo?"),
     C("Indeterminado"),
     C("PENDENTE")],
    [C("19"), C("Qual funcao desempenhada?"),
     C("Indicada pelo usuario: medica. Sem confirmacao publica."),
     C("INFORMACAO INICIAL PENDENTE")],
    [C("20"), C("Qual valor recebido?"),
     C("Indeterminado"),
     C("PENDENTE")],
    [C("21"), C("Qual periodo?"),
     C("Indeterminado"),
     C("PENDENTE")],
    [C("22"), C("Presta servicos em Jequitinhonha/MG?"),
     C("Indeterminado"),
     C("PENDENTE")],
    [C("23"), C("Presta servicos em unidade custeada por Jequitinhonha?"),
     C("Indeterminado"),
     C("PENDENTE")],
    [C("24"), C("Pagamentos dela dependem de repasses municipais?"),
     C("Indeterminado"),
     C("PENDENTE")],
    [C("25"), C("Consorcio e presidido por Nilo?"),
     C("CIMVAJER e presidido por Nilo. CIMBAJE NAO. CIM Jequitinhonha "
       "NAO consta como presidido por Nilo."),
     C("FATO COMPROVADO sobre CIMVAJER")],
    [C("26"),
     C("Henrique possui poder de fiscalizar / autorizar / controlar / "
       "influenciar contrato em que Barbara atua?"),
     C("Indeterminado - depende da confirmacao do vinculo de Barbara e do "
       "instrumento contratual"),
     C("HIPOTESE INVESTIGATIVA CENTRAL")],
    [C("27"), C("Quem e o fiscal formal do contrato?"),
     C("NAO IDENTIFICADO"),
     C("PENDENTE")],
    [C("28"), C("Quem atesta a execucao dos servicos?"),
     C("NAO IDENTIFICADO"),
     C("PENDENTE")],
    [C("29"), C("Quem autoriza pagamentos?"),
     C("NAO IDENTIFICADO"),
     C("PENDENTE")],
    [C("30"), C("Existe declaracao de impedimento, suspeicao ou conflito?"),
     C("NAO LOCALIZADA"),
     C("PENDENTE")],
    [C("31"), C("Existe parecer juridico sobre a situacao?"),
     C("NAO LOCALIZADO"),
     C("PENDENTE")],
    [C("32"), C("Existe manifestacao da controladoria?"),
     C("NAO LOCALIZADA"),
     C("PENDENTE")],
    [C("33"), C("Existe segregacao adequada de funcoes?"),
     C("Indeterminado - sem o organograma e atos de delegacao, nao se pode "
       "afirmar"),
     C("PENDENTE")],
    [C("34"), C("Beneficio economico familiar potencial?"),
     C("HIPOTETICO: caso confirmado o casamento e a prestacao de servicos "
       "remunerada por contrato/credenciamento sob orbita do Secretario, "
       "havera beneficio economico familiar indireto."),
     C("HIPOTESE INVESTIGATIVA")],
    [C("35"), C("Risco de violacao a impessoalidade?"),
     C("Sim, se confirmados os pressupostos (CF/88, art. 37, caput)"),
     C("HIPOTESE INVESTIGATIVA")],
    [C("36"), C("Risco de violacao a moralidade?"),
     C("Sim, se confirmados os pressupostos"),
     C("HIPOTESE INVESTIGATIVA")],
    [C("37"), C("Risco de conflito de interesse?"),
     C("Sim, se confirmados os pressupostos (Lei 12.813/2013 por analogia "
       "no ambito municipal e principios constitucionais)"),
     C("HIPOTESE INVESTIGATIVA")],
    [C("38"), C("Risco de contratacao indireta indevida?"),
     C("Sim, se servicos forem prestados via CIMVAJER (presidido por Nilo) "
       "ou outro consorcio sob influencia"),
     C("HIPOTESE INVESTIGATIVA")],
    [C("39"), C("Documentos faltantes"),
     C("Vide tabela do Modulo 18"),
     C("---")],
]
story.append(tabela(henrique,
                   col_widths=[0.9 * cm, 4.5 * cm, 7.5 * cm, 3 * cm],
                   font_size=7.5))

story.append(P("8.1 Sintese do caso", H2))
story.append(P(
    "<b>O nucleo da hipotese</b> consiste em: (a) confirmar o vinculo "
    "conjugal Henrique x Barbara via certidao publica ou declaracao TSE; "
    "(b) confirmar prestacao remunerada de Barbara para o Municipio ou "
    "consorcio do qual o Municipio participa; (c) confirmar poder "
    "decisorio de Henrique (gestao/fiscalizacao/atesto/autorizacao) sobre "
    "o instrumento que remunera Barbara. <b>Os tres elementos somados "
    "configuram, em tese, conflito de interesse violador dos principios "
    "constitucionais da impessoalidade e moralidade administrativas, e "
    "potencial enquadramento na Lei 8.429/1992, art. 11.</b> Ainda assim, "
    "<u>nenhum dos tres elementos esta documentalmente confirmado na "
    "presente pesquisa</u> - razao pela qual este e o achado de maior "
    "prioridade para diligencia complementar.", BODY))
story.append(PageBreak())


# =========== 9. LICITACOES MUNICIPAIS ===========
story.append(P("9. Licitacoes municipais identificadas", H1))
story.append(P(
    "Foram confirmados, via portal Alerta Licitacao (que agrega PNCP), os "
    "seguintes processos com valores e datas publicas:", BODY))
licit = [
    [CB("Processo"), CB("Modalidade / Objeto"), CB("Valor"),
     CB("Data abertura"), CB("Origem"), CB("Risco")],
    [C("Edital 011/2026<br/>PNCP-18083659000114-1-000037-2026"),
     C("Registro de Precos - aquisicao de materiais de expediente, "
       "escritorio e afins para as Secretarias Municipais"),
     C("R$ 4.804.776,00"),
     C("01/06/2026 08:00"),
     C("PNCP / Alerta Licitacao"),
     C("Atencao - valor expressivo, objeto generico, dispersao entre "
       "secretarias")],
    [C("Chamamento Publico 14/2026<br/>PNCP-18083659000114-1-000022-2026"),
     C("Registro de Precos - prestacao de servicos de alimentacao "
       "(refeicoes prontas) e hospedagem"),
     C("R$ 1.697.940,00"),
     C("31/12/2026 17:00"),
     C("PNCP / Alerta Licitacao"),
     C("Atencao - objeto historicamente associado a eventos, "
       "deslocamentos e contratacoes diretas. Verificar termo de "
       "referencia.")],
]
story.append(tabela(licit,
                   col_widths=[3 * cm, 5 * cm, 1.7 * cm, 1.8 * cm,
                               2 * cm, 2.5 * cm],
                   font_size=7.5))
story.append(P("Observacao: este levantamento NAO esgota o universo de "
              "processos licitatorios do municipio. O portal da prefeitura "
              "indica 23 processos em 2025 e 55 em 2024, alem de processos "
              "anteriores. A cobertura adequada exigira coleta sistematica "
              "no PNCP, no Diario Oficial da AMM e no portal municipal.", BODY))
story.append(PageBreak())


# =========== 10. CONTRATACOES DIRETAS ===========
story.append(P("10. Contratacoes diretas, dispensas, inexigibilidades e "
              "credenciamentos", H1))
story.append(P(
    "Foi identificada a existencia de PDF intitulado "
    "'EXTRATO-DISPENSA.pdf' no diretorio publico "
    "jequitinhonha.mg.gov.br/uploads/licitacao/, indicando dispensas "
    "publicadas no periodo. O numero exato, objeto, contratado e valor "
    "individualizados <b>nao foram acessiveis</b> automaticamente (HTTP "
    "403). Constam tambem nos resultados de busca:", BODY))
story.append(P(
    "&bull; <b>Minuta de contrato - Processo Licitatorio nº 049/2024</b> "
    "(documento 'MINUTA-DO-CONTRATO_(289).pdf');<br/>"
    "&bull; <b>Contrato Administrativo nº 021/2024</b> (documento "
    "'CONTRATO_(810).pdf');<br/>"
    "&bull; <b>Contrato nº 090/2024</b> (documento 'CONTRATO-No-0902024_(789).pdf');<br/>"
    "&bull; <b>Publicacao AMM/Diario Oficial 20/06/2024</b> com extrato do "
    "Contrato nº 16/2024 do Processo Licitatorio nº 79/2024 "
    "('PUB-AMM-DIPROM.pdf').", BODY))
story.append(P(
    "<b>Pendente - LAI prioritaria:</b> relacao completa de dispensas e "
    "inexigibilidades 2021-2026 com objeto, contratado, valor, justificativa, "
    "fiscal e ordenador.", BODY))
story.append(PageBreak())


# =========== 11. EMPRESAS ===========
story.append(P("11. Empresas contratadas - analise cadastral preliminar", H1))
story.append(P(
    "Esta tabela sera preenchida na fase 2 da investigacao, mediante coleta "
    "sistematica de extratos de contratos publicados no Diario Oficial dos "
    "Municipios Mineiros (AMM) e cruzamento com Receita Federal/CNPJ.ws/QSA. "
    "O presente relatorio nao apresenta empresas individualizadas a fim de "
    "evitar exposicao indevida sem confirmacao multiplas fontes.", BODY))
story.append(P(
    "<b>Metodologia recomendada para a fase 2:</b><br/>"
    "1. Baixar todos os PDFs de jequitinhonha.mg.gov.br/uploads/licitacao/ "
    "(navegacao manual);<br/>"
    "2. Extrair pares (CNPJ, contratado, contratante, valor) de cada "
    "extrato/contrato;<br/>"
    "3. Para cada CNPJ, consultar QSA na Receita Federal e historico "
    "societario;<br/>"
    "4. Cruzar CNPJs com TSE-Doacoes (campanhas 2020, 2022, 2024) e com "
    "PNCP de outros municipios;<br/>"
    "5. Sinalizar coincidencias de endereco, telefone, e-mail, contador, "
    "representante, procurador.", BODY))
story.append(PageBreak())


# =========== 12. CORRELACOES ===========
story.append(P("12. Correlacoes entre pessoas, empresas e consorcios", H1))
story.append(P(
    "As correlacoes documentadas ate o momento sao apresentadas a seguir. "
    "Coincidencias onomasticas sao sinalizadas como HIPOTESE.", BODY))

correlacoes = [
    [CB("Entidade A"), CB("Entidade B"), CB("Tipo de vinculo"),
     CB("Fonte"), CB("Classificacao")],
    [C("Nilo Barbuda Souto"), C("Ana Maria Moreira Souto"),
     C("Conjugal"),
     C("Estado de Minas; O Tempo; Pleno News"),
     C("FATO COMPROVADO")],
    [C("Nilo Barbuda Souto"), C("Fernando Moreira Souto"),
     C("Filho (falecido)"),
     C("Comunicado oficial da Prefeitura (luto 04/05/2026)"),
     C("FATO COMPROVADO")],
    [C("Nilo Barbuda Souto"), C("CIMVAJER"),
     C("Presidente do consorcio"),
     C("cimvajer.mg.gov.br/pagina/diretoria-excutiva-20252026"),
     C("FATO COMPROVADO")],
    [C("Nilo Barbuda Souto"), C("Prefeitura de Jequitinhonha"),
     C("Prefeito"),
     C("TSE; CNN Brasil; O Tempo"),
     C("FATO COMPROVADO")],
    [C("Jequitinhonha/MG"), C("CIMBAJE"),
     C("Municipio consorciado"),
     C("Cosecs-MG; cimbaje.mg.gov.br"),
     C("FATO COMPROVADO")],
    [C("Henrique Ramos de Sousa"), C("Secretaria de Saude de Jequitinhonha"),
     C("Secretario titular"),
     C("Portal Prefeitura (via infosaude.com.br); fetch direto retornou 403"),
     C("INDICIO FORTE")],
    [C("Henrique Ramos de Sousa"), C("Barbara Dias Brito"),
     C("Conjugal (alegado)"),
     C("Informacao inicial do usuario"),
     C("INFORMACAO INICIAL PENDENTE")],
    [C("Henrique 'Ramos' de Sousa"), C("Julimara 'Ramos' Brito"),
     C("Coincidencia onomastica - possivel parentesco"),
     C("Analise propria"),
     C("HIPOTESE INVESTIGATIVA")],
    [C("Julimara Ramos 'Brito'"), C("Barbara Dias 'Brito'"),
     C("Coincidencia onomastica - possivel parentesco"),
     C("Analise propria"),
     C("HIPOTESE INVESTIGATIVA")],
    [C("Ana Maria 'Moreira' Souto"), C("Marco Antonio 'Moreira'"),
     C("Coincidencia onomastica - possivel parentesco"),
     C("Analise propria"),
     C("HIPOTESE INVESTIGATIVA")],
    [C("Laura 'Botelho' Antunes"), C("Roberto Botelho (PSDB)"),
     C("Coincidencia onomastica - possivel parentesco entre indicada como "
       "agente publica e principal opositor do prefeito"),
     C("Analise propria"),
     C("HIPOTESE INVESTIGATIVA")],
    [C("CIM Jequitinhonha"), C("Prefeitura de Saquarema/RJ"),
     C("Adesao a Ata 065/2024 do PE 033/2024"),
     C("licitacoes.saquarema.rj.gov.br"),
     C("FATO COMPROVADO - mostra alcance interestadual do consorcio")],
]
story.append(tabela(correlacoes,
                   col_widths=[3.2 * cm, 3.2 * cm, 3.5 * cm,
                               3.2 * cm, 2.9 * cm], font_size=7.5))
story.append(PageBreak())


# =========== 13. FLUXOS FINANCEIROS ===========
story.append(P("13. Fluxos financeiros e estrutura orcamentaria", H1))
story.append(P(
    "Esta secao demanda extracao estruturada do Portal da Transparencia do "
    "Municipio. As fontes consultadas confirmam que o Portal da "
    "Transparencia da Uniao mantem pagina propria para o municipio "
    "(IBGE 3135803), com dados de transferencias e convenios federais. "
    "O Portal da Transparencia Municipal proprio retorna erros de acesso "
    "automatizado e exige navegacao manual.", BODY))
story.append(P(
    "<b>Indicadores recomendados para construcao da serie historica:</b><br/>"
    "1. Receita Corrente Liquida (RCL) e despesa com saude (% da RCL, "
    "comparado ao piso constitucional de 15%);<br/>"
    "2. Repasses do Municipio ao CIMVAJER (contrato de rateio) e ao CIMBAJE;<br/>"
    "3. Top 10 fornecedores por volume pago em 2024 e 2025;<br/>"
    "4. Concentracao mensal de pagamentos por fornecedor (Z-score);<br/>"
    "5. Variacao percentual entre valor empenhado, liquidado e pago;<br/>"
    "6. Pagamentos por dispensa em comparacao com pregao - serie historica.",
    BODY))
story.append(PageBreak())


# =========== 14. DIAGRAMAS ===========
story.append(P("14. Diagramas de rede e fluxogramas", H1))
story.append(P(
    "Os diagramas a seguir estao expressos em sintaxe <b>Mermaid</b>, padrao "
    "aberto reproduzivel em qualquer renderizador online (mermaid.live, "
    "GitHub markdown, Notion etc.) ou via CLI (mmdc).", BODY))

story.append(P("14.1 Rede geral - estrutura politico-administrativa", H3))
mermaid1 = """flowchart TB
    PM["Prefeitura Municipal de Jequitinhonha"]
    CM["Camara Municipal"]
    Nilo["Nilo Barbuda Souto<br/>Prefeito 2025-2028"]
    Vice["Ze Rolinha<br/>Vice-Prefeito"]
    SecSau["Secretaria Municipal de Saude"]
    Henrique["Henrique Ramos de Sousa<br/>Secretario de Saude"]
    Ana["Ana Maria Moreira Souto<br/>Esposa - sem cargo localizado"]
    Fernando["Fernando Moreira Souto<br/>(falecido 04/05/2026)"]
    CIMVAJER["CIMVAJER<br/>presidido por Nilo"]
    CIMBAJE["CIMBAJE<br/>presidido por Marcio Ferreira Souto"]
    CIMJEQ["CIM Jequitinhonha<br/>sede Diamantina"]

    PM --> Nilo
    PM --> Vice
    PM --> SecSau
    SecSau --> Henrique
    Nilo -. casado .-> Ana
    Nilo -. pai .-> Fernando
    Nilo ==> CIMVAJER
    PM -.consorciado.-> CIMBAJE
    PM -.adesao a confirmar.-> CIMJEQ
    PM --> CM
"""
story.append(P(mermaid1.replace('\n', '<br/>').replace(' ', '&nbsp;'), CODE))

story.append(P("14.2 Rede Henrique - Barbara - consorcios - saude (hipotese)",
              H3))
mermaid2 = """flowchart LR
    Henrique["Henrique Ramos de Sousa<br/>Sec. Saude"]
    Barbara["Barbara Dias Brito<br/>(medica - pendente)"]
    Servicos["Servicos medicos<br/>(pendente)"]
    Pagamento["Pagamentos<br/>(pendente)"]
    SecSau["Secretaria de Saude"]
    CIMVAJER["CIMVAJER<br/>Nilo presidente"]
    Conflito["RISCO: conflito de<br/>interesse familiar"]

    Henrique -. conjugal alegada .-> Barbara
    SecSau --> Henrique
    SecSau -. contrato hipotese .-> Servicos
    CIMVAJER -. contrato hipotese .-> Servicos
    Servicos --> Barbara
    Barbara --> Pagamento
    Henrique -. fiscaliza/autoriza? .-> Servicos
    Henrique --> Conflito
    Pagamento --> Conflito
"""
story.append(P(mermaid2.replace('\n', '<br/>').replace(' ', '&nbsp;'), CODE))

story.append(P("14.3 Fluxograma de licitacao municipal (modelo)", H3))
mermaid3 = """flowchart TD
    A[Solicitacao da Secretaria] --> B[Estudo Tecnico Preliminar]
    B --> C[Termo de Referencia]
    C --> D[Pesquisa de Precos]
    D --> E[Mapa de Riscos]
    E --> F{Modalidade}
    F -->|Pregao| G[Edital]
    F -->|Dispensa| H[Justificativa + cotacoes]
    F -->|Inexigibilidade| I[Notoria especializacao / exclusividade]
    G --> J[Sessao publica]
    J --> K[Julgamento]
    K --> L[Adjudicacao]
    H --> L
    I --> L
    L --> M[Homologacao - Prefeito ou delegado]
    M --> N[Contrato]
    N --> O[Empenho]
    O --> P[Execucao + Fiscal designado]
    P --> Q[Atesto da nota fiscal]
    Q --> R[Liquidacao]
    R --> S[Ordem de pagamento - Ordenador]
    S --> T[Pagamento]
"""
story.append(P(mermaid3.replace('\n', '<br/>').replace(' ', '&nbsp;'), CODE))

story.append(P("14.4 Fluxograma do consorcio publico (modelo Lei 11.107/05)",
              H3))
mermaid4 = """flowchart LR
    M[Municipio] -->|Contrato de Rateio| C[Consorcio Publico]
    M -->|Contrato de Programa| C
    C -->|Licitacao propria| F1[Fornecedor 1]
    C -->|Credenciamento| F2[Pessoa fisica / profissional]
    C -->|Adesao a ata| F3[Outro municipio adere]
    F1 -->|Servico| M
    F2 -->|Servico| M
    M -->|Auditoria| TCE[TCE-MG]
"""
story.append(P(mermaid4.replace('\n', '<br/>').replace(' ', '&nbsp;'), CODE))
story.append(PageBreak())


# =========== 15. ACHADOS ===========
story.append(P("15. Achados investigativos estruturados", H1))


def achado(numero, titulo, classif, risco, pessoas, empresas, consorcios,
           contratos, fato, evidencias, fontes, correlacoes, possivel,
           norma, fortalece, enfraquece, faltantes, diligencias, orgao):
    blocos = [P(f"Achado n. {numero} - {titulo}", H2)]
    dados = [
        [CB("Classificacao"), C(classif)],
        [CB("Grau de risco"), C(risco)],
        [CB("Pessoas envolvidas"), C(pessoas)],
        [CB("Empresas envolvidas"), C(empresas)],
        [CB("Consorcios envolvidos"), C(consorcios)],
        [CB("Contratos / processos"), C(contratos)],
        [CB("Fato identificado"), C(fato)],
        [CB("Evidencias localizadas"), C(evidencias)],
        [CB("Fontes"), C(fontes)],
        [CB("Correlacoes encontradas"), C(correlacoes)],
        [CB("Possivel irregularidade"), C(possivel)],
        [CB("Norma potencialmente aplicavel"), C(norma)],
        [CB("Elementos que fortalecem a hipotese"), C(fortalece)],
        [CB("Elementos que enfraquecem a hipotese"), C(enfraquece)],
        [CB("Documentos faltantes"), C(faltantes)],
        [CB("Diligencias recomendadas"), C(diligencias)],
        [CB("Orgao competente para apuracao"), C(orgao)],
    ]
    blocos.append(tabela(dados, col_widths=[4.5 * cm, 11.5 * cm],
                        font_size=8))
    return blocos


for bloco in achado(
    "1",
    "Acumulo de cargos politico-administrativos: Prefeito de "
    "Jequitinhonha + Presidente do CIMVAJER",
    "FATO COMPROVADO (acumulo); HIPOTESE INVESTIGATIVA (risco de "
    "centralizacao e conflito)",
    "MEDIO",
    "Nilo Barbuda Souto",
    "Indeterminadas (a cruzar)",
    "CIMVAJER, Prefeitura Municipal",
    "Multiplos - todo o universo de contratos do CIMVAJER no mandato",
    "O Prefeito Municipal de Jequitinhonha (ordenador de despesa do "
    "municipio) exerce simultaneamente a presidencia da Diretoria "
    "Executiva 2025/2026 do CIMVAJER (ordenador de despesa do consorcio), "
    "com posse em 03/01/2025.",
    "Pagina cimvajer.mg.gov.br/pagina/diretoria-excutiva-20252026; perfil "
    "TSE/O Tempo; resultado eleitoral CNN.",
    "CNN Brasil; O Tempo; CIMVAJER",
    "Nilo (Prefeito) <-> Nilo (Presidente CIMVAJER); CIMVAJER <-> demais "
    "prefeitos do Vale.",
    "Concentracao de poder de contratacao + risco de fracionamento e "
    "fornecedores comuns sem segregacao formal de funcoes.",
    "CF/88 art. 37 (impessoalidade/moralidade); Lei 11.107/2005; Lei "
    "14.133/2021 (impedimentos); Lei 8.429/1992 art. 11.",
    "Acumulo simultaneo; mesmo ente possui interesse contratual em ambos "
    "os lados; objeto multifinalitario amplo.",
    "Lei 11.107/2005 admite presidencia rotativa de chefe de Executivo; "
    "acumulo nao e per se ilicito.",
    "Atas de assembleia do CIMVAJER; relacao de contratos 2025-2026; "
    "lista de fornecedores; pareceres juridicos das contratacoes.",
    "(i) LAI ao CIMVAJER para contratos 2025-2026; (ii) cruzamento de "
    "CNPJs com PNCP da Prefeitura; (iii) verificar declaracoes de "
    "impedimento; (iv) auditoria do TCE-MG.",
    "TCE-MG; Ministerio Publico de MG; Camara Municipal de Jequitinhonha; "
    "controle externo dos demais municipios consorciados.",
):
    story.append(bloco)

for bloco in achado(
    "2",
    "Licitacoes suspensas pelo TCE-MG em consorcios da regiao de "
    "Jequitinhonha",
    "FATO COMPROVADO (suspensoes); HIPOTESE INVESTIGATIVA (impacto sobre "
    "Jequitinhonha como ente consorciado/aderente)",
    "ALTO",
    "Marcio Ferreira Souto (Presidente CIMBAJE); demais presidentes dos "
    "consorcios suspensos",
    "A confirmar (empresas vencedoras das licitacoes suspensas)",
    "CIMBAJE; CIM Jequitinhonha",
    "CIMBAJE - licitacao de uniformes (Denuncia TCE n. 1.181.348, "
    "Primeira Camara em 10/12); CIM Jequitinhonha - Pregao Eletronico n. "
    "52/2025 (engenharia)",
    "O TCE-MG suspendeu licitacoes de nove consorcios mineiros que somam "
    "mais de R$ 2 bilhoes. Entre os afetados estao o CIMBAJE (do qual "
    "Jequitinhonha e municipio consorciado) e o CIM Jequitinhonha.",
    "Reportagem do Diario do Comercio (diariodocomercio.com.br/legislacao/"
    "tce-mg-suspende-licitacoes-consorcios-publicos/); referencia direta a "
    "Denuncia TCE n. 1.181.348.",
    "Diario do Comercio; TCE-MG e-Consulta",
    "Decisoes vinculadas a area de uniformes e a engenharia, ambas com "
    "alcance multimunicipal.",
    "Possiveis irregularidades em editais (clausulas restritivas, "
    "indices contabeis, exigencias desproporcionais).",
    "Lei 14.133/2021 (art. 18, 23 e 169); Lei 11.107/2005; CF/88 art. 37.",
    "Decisao do TCE-MG ja proferida em concreto.",
    "Decisao especifica restrita a essas licitacoes - nao significa "
    "irregularidade sistemica do consorcio.",
    "Acordao TCE-MG na Denuncia 1.181.348 e demais; comprovantes de "
    "adesao/repasses de Jequitinhonha a esses consorcios.",
    "Consulta processual TCE-MG; LAI a CIMBAJE e CIM Jequitinhonha; "
    "cruzar repasses no Portal da Transparencia.",
    "TCE-MG; Ministerio Publico de Contas; Camara Municipal.",
):
    story.append(bloco)

for bloco in achado(
    "3",
    "Coincidencias onomasticas sugestivas dentro do nucleo "
    "politico-administrativo",
    "HIPOTESE INVESTIGATIVA",
    "MEDIO",
    "Henrique Ramos de Sousa; Julimara Ramos Brito; Barbara Dias Brito; "
    "Ana Maria Moreira Souto; Marco Antonio Moreira; Laura Botelho "
    "Antunes; Roberto Botelho",
    "---",
    "Indireto",
    "---",
    "Cinco grupos de sobrenomes coincidem dentro do conjunto investigado: "
    "(i) Ramos: Henrique x Julimara; (ii) Brito: Julimara x Barbara; (iii) "
    "Moreira: Ana Maria x Marco Antonio; (iv) Souto: Nilo x Fernando x "
    "Marcio Ferreira Souto (presidente do CIMBAJE - homonimia ou "
    "parentesco?); (v) Botelho: Laura x Roberto (opositor).",
    "Analise comparativa dos nomes informados pelo usuario com nomes "
    "publicos.",
    "Informacao inicial do usuario; resultado TSE 2024; reportagens.",
    "Sobrenomes podem indicar grupos familiares dentro da Administracao.",
    "Possivel nepotismo cruzado (SV 13 STF) caso confirmados parentescos "
    "de ate 3 grau entre agentes publicos com hierarquia entre si.",
    "SV 13 STF; CF/88 art. 37; Lei 8.429/1992.",
    "Cinco coincidencias em conjunto reduzido aumentam a plausibilidade.",
    "Sobrenomes comuns no Vale do Jequitinhonha (Souto, Brito, Botelho); "
    "coincidencia nao prova parentesco.",
    "Certidoes de casamento; declaracoes de bens e familia ao TSE; "
    "atos de nomeacao; arvores genealogicas declaradas em concursos.",
    "(i) LAI a prefeitura para nomes completos e parentescos declarados; "
    "(ii) consulta ao TSE-DivulgaCand 2020/2022/2024; (iii) cruzamento "
    "com registros de sociedade civil.",
    "Camara Municipal (sindicancia); Controladoria; Ministerio Publico.",
):
    story.append(bloco)

for bloco in achado(
    "4",
    "Existencia de dispensas e extratos sem ampla transparencia "
    "automatizada",
    "INDICIO MEDIO",
    "MEDIO",
    "Equipe de licitacoes - nao individualizada",
    "A confirmar",
    "---",
    "Multiplos PDFs identificados em jequitinhonha.mg.gov.br/uploads/"
    "licitacao/ (CONTRATO_(810).pdf - Contrato 021/2024; "
    "CONTRATO-No-0902024_(789).pdf - Contrato 090/2024; "
    "MINUTA-DO-CONTRATO_(289).pdf - Processo 049/2024; PUB-AMM-DIPROM.pdf "
    "- extrato 16/2024 do PL 79/2024; EXTRATO-DISPENSA.pdf)",
    "A Prefeitura publica extratos e contratos em PDF, porem o acesso "
    "automatizado retorna HTTP 403, e os documentos nao sao expostos em "
    "interface estruturada (CSV/JSON) que permita auditoria. Isso pode "
    "fragilizar a Lei 12.527/2011 (transparencia ativa).",
    "Resultados de busca apontando URLs internas dos PDFs; respostas "
    "403 em coletas automatizadas.",
    "Search engine indexer; logs da pesquisa.",
    "Em si, e indicio de baixa interoperabilidade de dados, nao de fraude.",
    "Possivel violacao do dever de transparencia ativa.",
    "Lei 12.527/2011 (LAI), art. 8; CF/88 art. 5 XXXIII e XIV.",
    "PDFs existem; portal carece de exposicao de dados abertos.",
    "Pode haver excecoes tecnicas (manutencao, bloqueio de bots).",
    "Logs do servidor; politica de TI da Prefeitura.",
    "(i) verificar manualmente o portal; (ii) pedir LAI para dados "
    "abertos; (iii) representacao por descumprimento de LAI se aplicavel.",
    "Controladoria Geral do Estado / CGU; Camara Municipal; MP-MG.",
):
    story.append(bloco)

for bloco in achado(
    "5",
    "Hipotese central de conflito de interesse familiar na Secretaria "
    "Municipal de Saude (Henrique x Barbara Dias Brito)",
    "INFORMACAO INICIAL PENDENTE DE CONFIRMACAO DOCUMENTAL",
    "CRITICO (se confirmado)",
    "Henrique Ramos de Sousa; Barbara Dias Brito; Nilo Barbuda Souto",
    "A confirmar (empresa eventualmente interposta ou prestadora pessoa "
    "fisica)",
    "Eventualmente CIMVAJER, CIMBAJE, CIM Jequitinhonha ou contrato "
    "direto",
    "Eventualmente: contratos de credenciamento; contratos de programa; "
    "termos de adesao; ordens de servico",
    "Conforme informacao inicial fornecida pelo usuario, a medica Barbara "
    "Dias Brito seria esposa do Secretario Municipal de Saude Henrique "
    "Ramos de Sousa e prestaria servicos remunerados ao Municipio "
    "diretamente ou via consorcio. Nenhum dos tres elementos centrais "
    "(casamento, prestacao remunerada, poder decisorio do Secretario "
    "sobre o contrato) foi confirmado documentalmente nesta pesquisa.",
    "Indireta - registro publico do Secretario; pesquisas que NAO "
    "localizaram Barbara em fontes publicas (CRM/MG, CNES, Escavador).",
    "Informacao inicial do usuario; portal da Prefeitura (via infosaude).",
    "Se confirmado o casamento + a prestacao remunerada, configura-se "
    "vinculo familiar com possivel interferencia funcional.",
    "Conflito de interesse (Lei 12.813/2013 por analogia ao ambito "
    "municipal); violacao a impessoalidade (CF/88 art. 37); improbidade "
    "(Lei 8.429/1992 art. 11); SV 13 STF (em forma especifica).",
    "CF/88 art. 37; Lei 8.429/1992; Lei 12.813/2013; Decreto 10.889/2021; "
    "SV 13 STF; Lei 14.133/2021 art. 9.",
    "Posicao formal do Secretario; possivel poder decisorio sobre "
    "contratos de saude; hipotese de prestacao via consorcio (presidido "
    "pelo Prefeito - centralizacao de comando).",
    "Nao localizacao de Barbara em fontes publicas pode indicar tambem "
    "que ela nao tem vinculo formal - hipotese a confirmar nos dois "
    "sentidos.",
    "(i) Certidao de casamento Henrique x Barbara; (ii) CRM-MG de "
    "Barbara; (iii) CNES com vinculos profissionais; (iv) contratos / "
    "termos de credenciamento que a tenham por contratada; (v) folha de "
    "pagamento da Prefeitura e dos consorcios; (vi) parecer juridico "
    "sobre o eventual contrato; (vii) declaracao de impedimento do "
    "Secretario.",
    "(i) LAI a Prefeitura (Modulo 19); (ii) LAI ao CIMVAJER, CIMBAJE e "
    "CIM Jequitinhonha; (iii) consulta CRM-MG; (iv) busca CNES; (v) "
    "TSE-DivulgaCand (se Barbara tiver sido candidata, declara estado "
    "civil); (vi) representacao ao MP-MG e TCE-MG se confirmados os "
    "elementos.",
    "Ministerio Publico do Estado de MG (Promotoria do Patrimonio "
    "Publico); TCE-MG; Controladoria Municipal; Camara Municipal "
    "(eventual CPI).",
):
    story.append(bloco)
story.append(PageBreak())


# =========== 16. MATRIZ DE RISCO ===========
story.append(P("16. Matriz de risco consolidada", H1))
matriz = [
    [CB("Achado"), CB("Tipo de risco"), CB("Probabilidade"),
     CB("Impacto"), CB("Grau final"), CB("Prioridade")],
    [C("1 - Acumulo Prefeito + Presidente CIMVAJER"),
     C("Conflito de interesse / centralizacao"),
     C("Alta (fato)"),
     C("Medio (depende dos contratos)"),
     C("MEDIO"),
     C("2")],
    [C("2 - Licitacoes suspensas pelo TCE em consorcios da regiao"),
     C("Irregularidade licitatoria"),
     C("Alta (fato declarado pelo TCE)"),
     C("Alto (consorcios com Jequitinhonha)"),
     C("ALTO"),
     C("3")],
    [C("3 - Coincidencias onomasticas sugestivas"),
     C("Possivel nepotismo cruzado / parentesco"),
     C("Media-baixa (carece de prova)"),
     C("Alto (caso confirmado)"),
     C("MEDIO"),
     C("4")],
    [C("4 - Baixa interoperabilidade de dados de transparencia"),
     C("Violacao LAI (transparencia ativa)"),
     C("Media"),
     C("Medio"),
     C("MEDIO"),
     C("5")],
    [C("5 - Conflito de interesse familiar na Saude (Henrique x Barbara)"),
     C("Conflito + improbidade + ofensa a SV 13"),
     C("A confirmar"),
     C("Critico"),
     C("CRITICO (potencial)"),
     C("1 - PRIORIDADE MAXIMA")],
]
story.append(tabela(matriz,
                   col_widths=[3.5 * cm, 3.5 * cm, 2.5 * cm,
                               2.5 * cm, 1.8 * cm, 2.2 * cm],
                   font_size=8))
story.append(PageBreak())


# =========== 17. ENQUADRAMENTO ===========
story.append(P("17. Enquadramento juridico preliminar", H1))
enquad = [
    [CB("Fato"), CB("Norma potencialmente aplicavel"), CB("Observacao")],
    [C("Acumulo Prefeito + Presidente do CIMVAJER"),
     C("Lei 11.107/2005 (admite); CF/88 art. 37 (caput); Lei 14.133/2021 "
       "(impedimentos do art. 9); Lei 8.429/1992 art. 11"),
     C("Acumulo legal, mas exige segregacao e impedimentos pontuais")],
    [C("Eventual contratacao de conjuge do Secretario por orgao sob "
       "influencia do Secretario"),
     C("CF/88 art. 37, caput (impessoalidade); SV 13 STF; Lei 8.429/1992 "
       "art. 11; Lei 12.813/2013 por analogia; Lei 14.133/2021 art. 9"),
     C("Se confirmado, e o nucleo da apuracao - risco critico")],
    [C("Licitacoes suspensas em consorcios da regiao"),
     C("Lei 14.133/2021; Lei 8.666/1993 (atos anteriores); Lei 8.429/1992"),
     C("Decisoes do TCE-MG ja existentes - basta cumprir e cruzar")],
    [C("Eventuais dispensas reiteradas / fracionamento"),
     C("Lei 14.133/2021 arts. 75, 76; CP arts. 312, 317, 332; Lei 8.429/1992"),
     C("Pendente de levantamento sistematico")],
    [C("Baixa transparencia ativa"),
     C("Lei 12.527/2011 art. 8; LC 131/2009; LRF; LGPD"),
     C("Pode gerar representacao a CGU/MP")],
    [C("Possiveis empresas interpostas / sem estrutura"),
     C("Lei 14.133/2021 (habilitacao); Lei 8.429/1992; CP arts. 89-99 "
       "da Lei 8.666 (revogados); CP art. 337-E (frustracao de "
       "licitacao)"),
     C("Apenas hipotetico ate confirmacao com QSA, RFB, capital social, "
       "endereco operacional")],
]
story.append(tabela(enquad,
                   col_widths=[5 * cm, 7 * cm, 4 * cm],
                   font_size=8))
story.append(PageBreak())


# =========== 18. DOCUMENTOS FALTANTES ===========
story.append(P("18. Documentos faltantes e diligencias necessarias", H1))
falt = [
    [CB("Documento"), CB("Por que importa"), CB("Quem deve ter"),
     CB("Prioridade")],
    [C("Portaria de nomeacao de Henrique Ramos de Sousa como "
       "Secretario de Saude"),
     C("Confirma data, atribuicoes e poderes - fundamenta os Achados 1 e 5"),
     C("Prefeitura - Recursos Humanos / Gabinete"),
     C("ALTA")],
    [C("Certidao de casamento Henrique x Barbara"),
     C("Confirma o vinculo familiar - elemento central do Achado 5"),
     C("Cartorio do domicilio; eventualmente declarada em TSE"),
     C("ALTA")],
    [C("CRM-MG e CNES de Barbara Dias Brito"),
     C("Confirma profissao e vinculos com estabelecimentos de saude"),
     C("CRM-MG; Ministerio da Saude"),
     C("ALTA")],
    [C("Atos de nomeacao de Julimara Ramos Brito, Marco Antonio "
       "Moreira, Laura Botelho Antunes"),
     C("Confirma cargo, funcao e relacao hierarquica - fundamenta o "
       "Achado 3"),
     C("Prefeitura - Recursos Humanos"),
     C("ALTA")],
    [C("Estatuto, protocolo de intencoes e contrato de consorcio publico "
       "do CIMVAJER"),
     C("Define poderes do presidente e procedimentos de contratacao - "
       "fundamenta o Achado 1"),
     C("CIMVAJER; Camara Municipal (que ratifica)"),
     C("ALTA")],
    [C("Relacao de contratos do CIMVAJER 2025-2026 com partes, objeto, "
       "valor"),
     C("Permite cruzar com Prefeitura e demais consorcios"),
     C("CIMVAJER"),
     C("ALTA")],
    [C("Relacao de credenciamentos da Saude 2021-2026"),
     C("Identifica prestadores medicos individualizados - fundamenta os "
       "Achados 4 e 5"),
     C("Prefeitura - Secretaria de Saude"),
     C("ALTA")],
    [C("Acordaos / decisoes do TCE-MG nas Denuncias contra CIMBAJE e "
       "CIM Jequitinhonha"),
     C("Documenta as irregularidades ja reconhecidas e seus efeitos"),
     C("TCE-MG - e-Consulta"),
     C("ALTA")],
    [C("Folha de pagamento da Prefeitura e dos consorcios (Barbara, "
       "Julimara, Marco, Laura)"),
     C("Confirma ou afasta vinculos remuneratorios"),
     C("Prefeitura / Consorcios"),
     C("ALTA")],
    [C("Pareceres juridicos das contratacoes diretas 2024-2026"),
     C("Avalia adequacao legal e eventual conivencia"),
     C("Procuradoria Municipal"),
     C("MEDIA")],
    [C("Declaracoes de impedimento, suspeicao ou conflito de interesse"),
     C("Materializa observancia dos deveres funcionais"),
     C("Setor de licitacoes; controladoria"),
     C("MEDIA")],
    [C("Doacoes eleitorais 2020/2022/2024 declaradas no TSE"),
     C("Permite cruzar fornecedores x doadores de campanha"),
     C("TSE - DivulgaCandContas"),
     C("MEDIA")],
]
story.append(tabela(falt,
                   col_widths=[4.5 * cm, 5.5 * cm, 4 * cm, 2 * cm],
                   font_size=8))
story.append(PageBreak())


# =========== 19. LAI ===========
story.append(P("19. Pedidos de LAI prontos para protocolo", H1))
story.append(P(
    "A seguir, modelos de pedidos baseados na Lei 12.527/2011 (LAI), "
    "redigidos de forma especifica, com prazo legal de 20 dias, "
    "prorrogavel por 10. Sao reproduziveis pelo cidadao via "
    "www.acessoainformacao.gov.br ou pelo e-SIC municipal correspondente.",
    BODY))

lais = [
    ("LAI 01 - Prefeitura Municipal (Recursos Humanos)",
     "Solicito, com base na Lei 12.527/2011 e CF/88 art. 5, XXXIII: "
     "(a) relacao completa de servidores efetivos, comissionados, "
     "contratados temporarios, agentes politicos e terceirizados em "
     "exercicio na Prefeitura, com nome completo, CPF parcial, cargo, "
     "lotacao, data de admissao, ato/portaria de nomeacao e "
     "remuneracao bruta mensal, referente a 01/01/2021 a 31/05/2026; "
     "(b) atos de nomeacao especificos dos Secretarios Municipais em "
     "exercicio, em particular Saude, Obras, Educacao, Administracao, "
     "Financas, Transporte, Assistencia Social, Compras e Gabinete; "
     "(c) portaria de designacao de pregoeiros, agentes de contratacao "
     "e equipes de apoio (Lei 14.133/2021) atualmente em exercicio; "
     "(d) lista de fiscais e gestores de contratos com indicacao do "
     "contrato fiscalizado/gerido."),
    ("LAI 02 - Secretaria Municipal de Saude",
     "Solicito: (a) relacao de medicos, dentistas e demais profissionais "
     "de saude credenciados ou contratados pelo municipio, com nome, "
     "CRM/CRO, especialidade, unidade de exercicio, carga horaria, "
     "vinculo (estatutario, contratado temporario, credenciado, "
     "consorcio), valor mensal pago em 2024, 2025 e 2026; (b) "
     "esclarecer se a medica BARBARA DIAS BRITO presta servicos ao "
     "municipio direta ou indiretamente (incluindo por meio do "
     "CIMVAJER, CIMBAJE, CIM Jequitinhonha ou qualquer outro "
     "consorcio ou entidade de saude), com indicacao do instrumento "
     "juridico, objeto, valor, periodo, unidade de prestacao e fiscal "
     "designado; (c) copia integral dos contratos, termos de "
     "credenciamento ou ordens de servico relacionadas; (d) parecer "
     "juridico que tenha avaliado eventual conflito de interesse em "
     "razao da relacao familiar entre o Secretario e a medica; (e) "
     "declaracoes de impedimento ou suspeicao protocoladas pelo "
     "Secretario."),
    ("LAI 03 - Setor de Licitacoes",
     "Solicito relacao completa, em formato aberto (CSV ou XLSX), de "
     "todos os processos licitatorios (pregao, concorrencia, "
     "concurso, leilao, dialogo competitivo), dispensas, "
     "inexigibilidades, chamamentos publicos e credenciamentos "
     "realizados entre 01/01/2021 e 31/05/2026, com os seguintes "
     "campos: numero do processo, modalidade, objeto, secretaria "
     "demandante, valor estimado, valor contratado, empresa(s) "
     "participante(s) com CNPJ, empresa vencedora, pregoeiro, "
     "fiscal, gestor, ordenador, data de publicacao, link para "
     "edital e contrato."),
    ("LAI 04 - Controladoria Geral do Municipio",
     "Solicito: (a) plano anual de auditorias 2024-2026; (b) "
     "relatorios de auditoria concluidos no periodo; (c) achados nao "
     "saneados; (d) registros de denuncias recebidas pela "
     "ouvidoria/controladoria envolvendo a Secretaria de Saude, "
     "consorcios publicos, contratos de obras e contratacoes diretas; "
     "(e) manifestacoes sobre potenciais conflitos de interesse "
     "envolvendo o Secretario de Saude."),
    ("LAI 05 - Procuradoria Municipal",
     "Solicito: (a) relacao de pareceres juridicos emitidos sobre "
     "contratacoes diretas (dispensas e inexigibilidades) 2024-2026; "
     "(b) pareceres sobre adesoes a atas de registro de precos de "
     "consorcios; (c) manifestacoes sobre eventual conflito de "
     "interesse no ambito da Secretaria de Saude."),
    ("LAI 06 - CIMVAJER",
     "Solicito: (a) estatuto, protocolo de intencoes, contrato de "
     "consorcio, contratos de rateio e de programa firmados com "
     "Jequitinhonha/MG; (b) relacao de membros do conselho fiscal e "
     "administrativo; (c) atas das assembleias 2023-2026; (d) "
     "resolucoes e portarias 2023-2026; (e) relacao completa de "
     "contratos, dispensas, inexigibilidades e credenciamentos "
     "2021-2026 com partes, objeto, valor; (f) folha de pagamento de "
     "profissionais credenciados; (g) valores repassados por "
     "Jequitinhonha/MG no periodo; (h) relacao dos profissionais que "
     "atendem em unidades de Jequitinhonha/MG; (i) esclarecer se a "
     "medica BARBARA DIAS BRITO tem ou teve vinculo formal com o "
     "consorcio."),
    ("LAI 07 - CIMBAJE",
     "Solicito: (a) estatuto, protocolo de intencoes, contratos de "
     "rateio e de programa firmados com Jequitinhonha/MG; (b) "
     "valores efetivamente repassados pelo municipio entre 2021 e "
     "2026; (c) relacao de contratos, adesoes a ata e dispensas em "
     "favor de Jequitinhonha/MG; (d) status da Denuncia TCE-MG n. "
     "1.181.348 (uniformes escolares) e medidas adotadas pelo "
     "consorcio em cumprimento da decisao; (e) esclarecer se a "
     "medica BARBARA DIAS BRITO tem ou teve vinculo formal."),
    ("LAI 08 - CIM Jequitinhonha",
     "Solicito: (a) esclarecer se Jequitinhonha/MG e ente consorciado "
     "ou aderente a atas de registro de precos; (b) caso afirmativo, "
     "relacao das adesoes 2021-2026 com objeto, valor e empresa; (c) "
     "status do Pregao Eletronico n. 52/2025 (engenharia, suspenso "
     "pelo TCE-MG) e medidas adotadas em cumprimento."),
    ("LAI 09 - Camara Municipal",
     "Solicito: (a) relacao de requerimentos, indicacoes, projetos de "
     "lei, mocoes e CPIs em tramite ou concluidos 2021-2026 sobre "
     "saude, consorcios, contratacoes e patrimonio; (b) relatorios "
     "de fiscalizacao da Camara sobre contas anuais do Executivo; "
     "(c) atas das sessoes em que foram discutidos contratos e "
     "consorcios."),
]
for tit, txt in lais:
    story.append(P(tit, H3))
    story.append(P(txt, BODY))
story.append(PageBreak())


# =========== 20. ENCAMINHAMENTOS ===========
story.append(P("20. Recomendacoes de encaminhamento", H1))
encam = [
    [CB("Orgao"), CB("Materia / Acao recomendada")],
    [C("Ministerio Publico do Estado de Minas Gerais - Promotoria "
       "do Patrimonio Publico de Jequitinhonha"),
     C("Apresentar notitia criminis / representacao sobre o Achado 5 "
       "(hipotese de conflito de interesse familiar na Secretaria de "
       "Saude) APENAS APOS confirmacao dos pressupostos. Ate la, "
       "encaminhar pedido de instauracao de procedimento investigatorio "
       "preliminar com base no Achado 3 (coincidencias onomasticas).")],
    [C("Tribunal de Contas do Estado de MG - TCE-MG"),
     C("Acompanhar Denuncia 1.181.348 (CIMBAJE - uniformes) e Pregao "
       "Eletronico 52/2025 (CIM Jequitinhonha - engenharia). "
       "Representar para auditoria sobre o CIMVAJER (Achado 1) e sobre "
       "cumprimento da LAI pela Prefeitura (Achado 4).")],
    [C("Ministerio Publico de Contas / TCE-MG"),
     C("Avaliar enquadramento dos consorcios suspensos.")],
    [C("Controladoria Geral do Estado de MG (CGE/MG)"),
     C("Em caso de uso de recursos estaduais ou federais transferidos.")],
    [C("CGU - Controladoria-Geral da Uniao"),
     C("Em caso de uso de recursos federais (SUS, FNDE, etc.).")],
    [C("Camara Municipal de Jequitinhonha"),
     C("Protocolar requerimentos de informacao baseados nas LAI 01-09 e, "
       "se necessario, instaurar Comissao Parlamentar de Inquerito.")],
    [C("Conselho Regional de Medicina de MG"),
     C("Pedir confirmacao formal de inscricao da medica BARBARA DIAS "
       "BRITO e relacao de vinculos profissionais declarados.")],
    [C("Ministerio Publico Eleitoral"),
     C("Acompanhar eventuais doacoes eleitorais 2020/2022/2024 "
       "cruzadas com fornecedores municipais.")],
]
story.append(tabela(encam, col_widths=[5 * cm, 11 * cm], font_size=8.5))
story.append(PageBreak())


# =========== 21. CONCLUSAO ===========
story.append(P("21. Conclusao tecnica", H1))

story.append(P("21.1 Fatos comprovados", H2))
story.append(P(
    "<b>F1.</b> Nilo Barbuda Souto e Prefeito Municipal de Jequitinhonha/MG "
    "(mandato 2025-2028, PDT, n. 12, 59,87% dos votos validos).<br/>"
    "<b>F2.</b> Nilo Barbuda Souto preside a Diretoria Executiva 2025/2026 "
    "do CIMVAJER, com posse em 03/01/2025.<br/>"
    "<b>F3.</b> Ana Maria Moreira Souto e esposa do Prefeito Nilo Souto.<br/>"
    "<b>F4.</b> Fernando Moreira Souto, filho do Prefeito, faleceu em "
    "04/05/2026 em queda de aeronave em Belo Horizonte.<br/>"
    "<b>F5.</b> Henrique Ramos de Sousa figura como Secretario Municipal "
    "de Saude (registro institucional).<br/>"
    "<b>F6.</b> Jequitinhonha/MG e municipio consorciado do CIMBAJE.<br/>"
    "<b>F7.</b> CIMBAJE tem Denuncia TCE-MG 1.181.348 que suspendeu "
    "licitacao de uniformes (Primeira Camara, decisao em 10/12).<br/>"
    "<b>F8.</b> CIM Jequitinhonha teve Pregao Eletronico 52/2025 suspenso "
    "pelo TCE-MG.<br/>"
    "<b>F9.</b> Saquarema/RJ aderiu a Ata 065/2024 do PE 033/2024 do CIM "
    "Jequitinhonha (alcance interestadual confirmado).<br/>"
    "<b>F10.</b> Dois editais do PNCP do Municipio de Jequitinhonha "
    "totalizam R$ 6.502.716,00 (Edital 011/2026 e Chamamento 14/2026).",
    BODY))

story.append(P("21.2 Indicios fortes", H2))
story.append(P(
    "<b>IF1.</b> Existencia de equipe administrativa de licitacoes, mas "
    "nao identificada nominalmente em meio aberto.<br/>"
    "<b>IF2.</b> Existencia de contratos, dispensas e extratos publicados "
    "em uploads/licitacao do dominio municipal.", BODY))

story.append(P("21.3 Hipoteses investigativas", H2))
story.append(P(
    "<b>H1.</b> Acumulo Prefeito + Presidente do CIMVAJER pode gerar "
    "conflito sem segregacao de funcoes (Achado 1).<br/>"
    "<b>H2.</b> Conflito de interesse familiar Henrique x Barbara, se "
    "confirmados os pressupostos (Achado 5 - prioritario).<br/>"
    "<b>H3.</b> Possiveis nucleos familiares cruzados (Ramos/Brito/Moreira/"
    "Botelho) dentro da Administracao (Achado 3).", BODY))

story.append(P("21.4 Pontos nao confirmados", H2))
story.append(P(
    "Bárbara Dias Brito, Julimara Ramos Brito, Marco Antonio Moreira e "
    "Laura Botelho Antunes <b>nao foram localizados</b> em fontes publicas "
    "consultadas. Isso pode significar ausencia real de vinculo publico, "
    "ou simplesmente baixa exposicao automatizada do portal municipal. "
    "Diligencia manual e LAI sao indispensaveis para resolucao.", BODY))

story.append(P("21.5 Pontos descartados", H2))
story.append(P(
    "Nenhum ponto foi <b>descartado</b> no presente relatorio. Achados "
    "marcados como PENDENTE seguem em aberto.", BODY))

story.append(P("21.6 Contratos, consorcios e empresas de maior risco", H2))
story.append(P(
    "<b>Consorcios prioritarios para auditoria:</b><br/>"
    "1) CIMVAJER (presidido por Nilo Souto)<br/>"
    "2) CIMBAJE (Jequitinhonha consorciado; Denuncia TCE)<br/>"
    "3) CIM Jequitinhonha (pregao suspenso pelo TCE)<br/><br/>"
    "<b>Contratos prioritarios para auditoria (com base nos achados "
    "ate aqui):</b><br/>"
    "1) Eventuais credenciamentos medicos vinculados ao nome BARBARA "
    "DIAS BRITO;<br/>"
    "2) Adesoes do municipio a Atas de Registro de Precos do CIM "
    "Jequitinhonha (PE 33/2024, PE 52/2025, etc.);<br/>"
    "3) Contrato 16/2024 - PL 79/2024 (objeto a confirmar);<br/>"
    "4) Contrato 21/2024 e Contrato 90/2024 (objetos a confirmar);<br/>"
    "5) Edital 011/2026 (PNCP R$ 4,8 milhoes - materiais de "
    "expediente);<br/>"
    "6) Chamamento 14/2026 (PNCP R$ 1,7 milhao - alimentacao e "
    "hospedagem).", BODY))

story.append(P("21.7 Proximas diligencias (em ordem de prioridade)", H2))
story.append(P(
    "1. <b>Protocolar as LAI 01-09</b> (Modulo 19) e acompanhar prazos.<br/>"
    "2. <b>Confirmar a existencia de Barbara Dias Brito</b> via CRM-MG "
    "(consulta publica em portal.cfm.org.br) e CNES (cnes.datasus.gov.br).<br/>"
    "3. <b>Coletar manualmente</b> todos os PDFs em jequitinhonha.mg.gov.br/"
    "uploads/licitacao/ e extrair pares (CNPJ, contratado, valor).<br/>"
    "4. <b>Consultar a e-Consulta do TCE-MG</b> para historico de processos "
    "envolvendo Jequitinhonha, CIMVAJER, CIMBAJE e CIM Jequitinhonha.<br/>"
    "5. <b>Cruzar fornecedores</b> da Prefeitura e dos consorcios com "
    "doadores eleitorais (TSE-DivulgaCandContas) das eleicoes 2020, 2022 "
    "e 2024.<br/>"
    "6. <b>Verificar nomes</b> (Julimara, Marco Antonio Moreira, Laura "
    "Botelho Antunes) no Diario Oficial dos Municipios Mineiros e nos "
    "atos da Camara.<br/>"
    "7. <b>Em caso de confirmacao do Achado 5</b>, encaminhar "
    "representacao ao Ministerio Publico, ao TCE-MG e a Camara Municipal.",
    BODY))
story.append(PageBreak())


# =========== 22. ANEXOS ===========
story.append(P("22. Anexos, fontes e codigos de diagramas", H1))

story.append(P("22.1 Lista de fontes consultadas com data de acesso", H2))
anexos = [
    [CB("#"), CB("URL"), CB("Conteudo / Observacao")],
    [C("1"),
     C("cimvajer.mg.gov.br/pagina/diretoria-excutiva-20252026"),
     C("Diretoria 2025/2026 - presidencia de Nilo Souto")],
    [C("2"),
     C("cnnbrasil.com.br/eleicoes/nilo-souto-e-eleito-prefeito-de-"
       "jequitinhonha-mg/"),
     C("Resultado eleitoral 2024 - 59,87% votos validos")],
    [C("3"),
     C("otempo.com.br/eleicoes/2024/candidatos/minas-gerais/jequitinhonha/"
       "prefeito/nilo-souto-12"),
     C("Perfil eleitoral; idade 74; PDT; patrimonio R$ 2.699.185,51")],
    [C("4"),
     C("jequitinhonha.mg.gov.br/secretarias/"),
     C("Secretarias municipais (acesso direto retornou 403; indexada em "
       "buscadores)")],
    [C("5"),
     C("infosaude.com.br/cnes/176551-secretaria-municipal-de-saude-de-"
       "jequitinhonha.amp"),
     C("Registro institucional da SMS - Sec. Henrique Ramos de Sousa")],
    [C("6"),
     C("cisaje.mg.gov.br"),
     C("CISAJE - 23 municipios - sem Jequitinhonha")],
    [C("7"),
     C("cosecsmg.org.br/consorcio/cimbaje/35"),
     C("CIMBAJE - 16 municipios, INCLUI Jequitinhonha; CNPJ "
       "07.306.549/0001-58; sede em Jacinto/MG; presidente Marcio Ferreira "
       "Souto (Pedra Azul)")],
    [C("8"),
     C("cimbaje.mg.gov.br"),
     C("Portal oficial do CIMBAJE")],
    [C("9"),
     C("cismeje.mg.gov.br"),
     C("CISMEJE - 10 municipios do Medio Jequitinhonha (sem Jequitinhonha)")],
    [C("10"),
     C("cisevmj.com"),
     C("CIS/EVMJ - Vale Mucuri/Jequitinhonha - sede Teofilo Otoni")],
    [C("11"),
     C("cimjequitinhonha.mg.gov.br/licitacoes_filtro.php"),
     C("226 processos licitatorios identificados")],
    [C("12"),
     C("alertalicitacao.com.br/!municipios/3135803"),
     C("Edital 011/2026 e Chamamento 14/2026")],
    [C("13"),
     C("portaldatransparencia.gov.br/localidades/3135803-jequitinhonha"),
     C("Portal da Uniao - localidade Jequitinhonha")],
    [C("14"),
     C("diariodocomercio.com.br/legislacao/tce-mg-suspende-licitacoes-"
       "consorcios-publicos/"),
     C("9 consorcios mineiros com licitacoes suspensas pelo TCE-MG; "
       "Denuncia 1.181.348 contra CIMBAJE; Pregao 52/2025 do CIM "
       "Jequitinhonha")],
    [C("15"),
     C("licitacoes.saquarema.rj.gov.br/cat-licitacao/contrato-068-2025-"
       "adesao-a-ata-de-registro-de-precos-no-065-2024-pregao-eletronico-"
       "no-033-2024-consorcio-integrado-multifinalitario-do-vale-do-"
       "jequitinhonha-cim/"),
     C("Adesao interestadual de Saquarema/RJ ao CIM Jequitinhonha "
       "(Contrato 68/2025)")],
    [C("16"),
     C("em.com.br/gerais/2026/05/7411908-queda-de-aviao-em-bh-saiba-quem-"
       "sao-os-mortos-e-feridos.html"),
     C("Acidente aereo 04/05/2026 - vitima fatal: Fernando Moreira Souto")],
    [C("17"),
     C("otempo.com.br/cidades/2026/5/4/saiba-quem-era-o-filho-de-prefeito-"
       "morto-em-queda-de-aviao-em-bh-dedicado-e-pilar-da-familia"),
     C("Perfil de Fernando Moreira Souto - filho de Nilo - veterinario - "
       "casado - 2 filhos")],
    [C("18"),
     C("itatiaia.com.br/brasil/sudeste/mg/prefeito-de-jequitinhonha-mg-"
       "lamenta-morte-do-filho-em-queda-de-aviao-em-bh/"),
     C("Comunicado oficial da Prefeitura - luto - 04/05/2026")],
    [C("19"),
     C("portaldeprefeitura.com.br/brasil/queda-de-aviao-em-bh-filho-do-"
       "prefeito-de-jequitinhonha/620638/"),
     C("Confirmacao da identidade de Fernando")],
    [C("20"),
     C("gustavosantana.com.br/fotos/prefeito-nilo-souto-sua-esposa-ana-"
       "maria-e-amanda-de-jequitinhonha-891"),
     C("Registro fotografico publico - Prefeito, esposa Ana Maria e "
       "terceira pessoa")],
    [C("21"),
     C("camarajequitinhonha.mg.gov.br"),
     C("Camara Municipal - portal indexado")],
    [C("22"),
     C("jequitinhonha.mg.gov.br/uploads/licitacao/PUB-AMM-DIPROM.pdf"),
     C("Diario AMM 20/06/2024 - extrato Contrato 16/2024 do PL 79/2024 "
       "(acesso 403)")],
    [C("23"),
     C("jequitinhonha.mg.gov.br/uploads/licitacao/CONTRATO_(810).pdf"),
     C("Contrato Administrativo 021/2024 (acesso 403)")],
    [C("24"),
     C("jequitinhonha.mg.gov.br/uploads/licitacao/CONTRATO-No-0902024_(789).pdf"),
     C("Contrato 090/2024 (acesso 403)")],
    [C("25"),
     C("jequitinhonha.mg.gov.br/uploads/licitacao/MINUTA-DO-CONTRATO_(289).pdf"),
     C("Minuta de contrato do Processo 049/2024 (acesso 403)")],
    [C("26"),
     C("jequitinhonha.mg.gov.br/uploads/licitacao/EXTRATO-DISPENSA.pdf"),
     C("Extrato de dispensa (acesso 403)")],
]
story.append(tabela(anexos,
                   col_widths=[0.8 * cm, 8 * cm, 7.2 * cm],
                   font_size=7.5))
story.append(PageBreak())


# Sintaxe Mermaid completa em separado
story.append(P("22.2 Codigos Mermaid completos (anexos)", H2))
story.append(P(
    "Os codigos abaixo sao reproduziveis em mermaid.live ou em qualquer "
    "renderizador compativel.", BODY))

for tit, mer in [
    ("Diagrama 1 - Rede geral", mermaid1),
    ("Diagrama 2 - Henrique/Barbara/Consorcios", mermaid2),
    ("Diagrama 3 - Fluxograma de licitacao municipal", mermaid3),
    ("Diagrama 4 - Fluxograma de consorcio publico", mermaid4),
]:
    story.append(P(tit, H3))
    story.append(P(mer.replace('\n', '<br/>').replace(' ', '&nbsp;'), CODE))

story.append(P("22.3 Documentos NAO encontrados nesta investigacao", H2))
nao_enc = [
    [CB("Item"), CB("Tentativa realizada"), CB("Resultado")],
    [C("CRM-MG de Barbara Dias Brito"),
     C("Busca no Google + CRM-MG indexado"),
     C("Sem registro localizado")],
    [C("CNES de Barbara Dias Brito"),
     C("Busca no Escavador e em pesquisas indexadas"),
     C("Pessoa diferente (Barbara Soraya de Medeiros Brito)")],
    [C("Atos de nomeacao dos Secretarios Municipais"),
     C("Busca direta no portal municipal e em diario AMM"),
     C("HTTP 403; nao localizados em pesquisa automatizada")],
    [C("Atos de nomeacao de Julimara Ramos Brito"),
     C("Buscas indexadas"),
     C("Sem resultado")],
    [C("Atos de nomeacao de Laura Botelho Antunes"),
     C("Buscas indexadas"),
     C("Sem resultado")],
    [C("Marco Antonio Moreira - vinculo publico em Jequitinhonha"),
     C("Buscas indexadas"),
     C("Sem resultado")],
    [C("Estatuto e Contrato do CIMVAJER"),
     C("Busca direta"),
     C("HTTP 403; portal nao expoe estatuto em area publica indexada")],
    [C("Contratos individuais do CIMVAJER 2025-2026"),
     C("Busca direta"),
     C("HTTP 403")],
    [C("Relacao de credenciamentos da SMS de Jequitinhonha"),
     C("Busca indexada"),
     C("Nao localizada")],
]
story.append(tabela(nao_enc,
                   col_widths=[5 * cm, 5 * cm, 6 * cm],
                   font_size=8))

# ENCERRAMENTO
story.append(Spacer(1, 1 * cm))
story.append(P("Encerramento", H1))
story.append(P(
    "Este relatorio foi produzido com rigor metodologico e respeito aos "
    "principios da presuncao de inocencia, da impessoalidade e da "
    "proporcionalidade. Reitera-se que nenhuma das observacoes constitui "
    "acusacao definitiva contra qualquer pessoa fisica ou juridica - "
    "tratam-se de pontos de atencao baseados em fontes publicas, voltados "
    "a fundamentar diligencias regulares pelos orgaos competentes "
    "(Ministerio Publico, Tribunal de Contas, Controladoria Municipal, "
    "Camara Municipal). A confirmacao ou descarte dos pontos apresentados "
    "depende da obtencao dos documentos listados no Modulo 18 e do "
    "andamento das respostas as LAI elencadas no Modulo 19.", BODY))
story.append(Spacer(1, 0.5 * cm))
story.append(P(
    f"Emissao: {datetime.now().strftime('%d/%m/%Y as %H:%M')}", SMALL))
story.append(P(
    "Documento gerado automaticamente. Estrutura conforme briefing "
    "investigativo (Modulos 1 a 22). Codigo-fonte: scripts/"
    "gerar_relatorio_jequitinhonha.py.", SMALL))


# ------------------------------------------------------------------
# BUILD
# ------------------------------------------------------------------
doc = SimpleDocTemplate(
    OUTPUT,
    pagesize=A4,
    leftMargin=2 * cm,
    rightMargin=2 * cm,
    topMargin=2 * cm,
    bottomMargin=2 * cm,
    title="Relatorio Investigativo Preliminar - Jequitinhonha MG",
    author="Pesquisa OSINT - Fontes Publicas",
    subject="Licitacoes, contratos, consorcios publicos e vinculos",
)
doc.build(story, onFirstPage=_footer, onLaterPages=_footer)
print(f"OK: gerado {OUTPUT}")
