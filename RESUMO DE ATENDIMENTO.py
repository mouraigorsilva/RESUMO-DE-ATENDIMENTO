#RESUMO DO CHAMADO
# PARA RODAR CODIGO COLE ESSE COMANDO NO TERMINAL:  python -m streamlit run "c:/Users/Igor/OneDrive/Área de Trabalho/PYTHON/COD. RESUMO DE ATENDIMENTO/RESUMO DE ATENDIMENTO.py"
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
from fpdf import FPDF

st.set_page_config(page_title="FORTH REFRIGERAÇÃO", layout="wide")

def gerar_pdf_os(dados_os, pasta_fotos):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=False)  # Trava em 1 única página sem quebra automática

    # Cabeçalho compacto
    pdf.set_font("Helvetica", "B", 15)
    pdf.cell(0, 8, "FORTH REFRIGERAÇÃO", ln=True, align="C")
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(0, 6, f"ORDEM DE SERVIÇO Nº {dados_os['O.S. NUMERO']}", ln=True, align="C")
    pdf.ln(3)

    # Linha divisória
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(3)

    # Campos de texto simples
    campos_curtos = [
        ("Cliente", dados_os["CLIENTE"]),
        ("Contato", dados_os["CONTATO"]),
        ("Data de Abertura", dados_os["DATA DE ABERTURA"]),
        ("Data de Atendimento", dados_os["DATA DE ATENDIMENTO"]),
        ("Horário", f"{dados_os['HORA DE ENTRADA']} às {dados_os['HORA DE SAÍDA']}"),
        ("Equipamento", dados_os["EQUIPAMENTO"]),
        ("Equipamento Funcionando?", dados_os["EQUIPAMENTO FUNCIONANDO?"]),
        ("Técnico Responsável", dados_os["TECNICO"]),
    ]

    for titulo, valor in campos_curtos:
        pdf.set_font("Helvetica", "B", 9.5)
        pdf.cell(52, 6, f"{titulo}:", border=0)
        pdf.set_font("Helvetica", "", 9.5)
        pdf.cell(0, 6, str(valor), ln=True)

    pdf.ln(2)

    # Campos de texto longo (Relatórios)
    campos_longos = [
        ("PROBLEMA RELATADO", dados_os["PROBLEMA"]),
        ("PARECER TÉCNICO", dados_os["PARECER TECNICO"]),
        ("PEÇAS USADAS", dados_os["PECAS USADAS"]),
        ("PEÇAS NECESSÁRIAS", dados_os["PECAS NECESSARIAS"]),
    ]

    for titulo, texto in campos_longos:
        pdf.set_font("Helvetica", "B", 9)
        pdf.set_fill_color(230, 230, 230)
        pdf.cell(0, 6, f" {titulo}", ln=True, fill=True)
        pdf.set_font("Helvetica", "", 9)
        conteudo = str(texto) if str(texto).strip() else "Não informado."
        pdf.multi_cell(0, 5, conteudo, border=1)
        pdf.ln(2)

    # 1. PRIMEIRO: Anexar Fotos (se existirem) logo abaixo dos relatórios
    fotos_str = str(dados_os.get("FOTOS", "")).strip()
    lista_fotos = [f.strip() for f in fotos_str.split(",") if f.strip() and f.strip().lower() != "nan"]
    caminhos_validos = [pasta_fotos / nome for nome in lista_fotos if (pasta_fotos / nome).exists()]

    if caminhos_validos:
        pdf.ln(2)
        pdf.set_font("Helvetica", "B", 9)
        pdf.set_fill_color(230, 230, 230)
        pdf.cell(0, 6, " REGISTRO FOTOGRÁFICO DO ATENDIMENTO", ln=True, fill=True)
        pdf.ln(3)

        y_inicio_fotos = pdf.get_y()
        # Reserva espaço até Y=265 para deixar os últimos 30mm livres para as assinaturas
        espaco_disponivel = max(30, min(60, 265 - y_inicio_fotos))
        largura_foto = 58
        espaco_x = 8

        for idx, caminho_img in enumerate(caminhos_validos[:6]):
            coluna = idx % 3
            linha = idx // 3

            h_atual = (espaco_disponivel / 2 - 2) if len(caminhos_validos) > 3 else espaco_disponivel
            pos_x = 10 + coluna * (largura_foto + espaco_x)
            pos_y = y_inicio_fotos + linha * (h_atual + 4)

            pdf.image(str(caminho_img), x=pos_x, y=pos_y, w=largura_foto, h=h_atual, keep_aspect_ratio=True)

    # 2. POR ÚLTIMO: Bloco de Assinaturas fixo no final da página (Y = 278mm)
    pdf.set_y(278)
    y_assinatura = pdf.get_y()
    pdf.line(20, y_assinatura, 95, y_assinatura)
    pdf.line(115, y_assinatura, 190, y_assinatura)
    pdf.set_font("Helvetica", "", 8.5)
    pdf.cell(95, 5, "Assinatura do Técnico", align="C")
    pdf.cell(95, 5, "Assinatura do Cliente", align="C")

    return bytes(pdf.output())

# --- CAMINHOS DOS ARQUIVOS ---
caminho = Path(__file__).parent / "resumo de atendimento.csv"
caminho_clientes = Path(__file__).parent / "clientes.csv"
caminho_equipamentos = Path(__file__).parent / "equipamentos.csv"

# --- DADOS INICIAIS ---
dados_iniciais = [
    {"CLIENTE": "SPK EDEN", "CONTATO": ""},
    {"CLIENTE": "SPK SÃO MATEUS", "CONTATO": ""},
    {"CLIENTE": "SPK GUADALUPE", "CONTATO": ""},
    {"CLIENTE": "MTK ANCHIETA", "CONTATO": ""},
    {"CLIENTE": "MTK HIGIENÓPLIS", "CONTATO": ""},
    {"CLIENTE": "FRIGANSO SJM", "CONTATO": ""},
    {"CLIENTE": "FRIGANSO PENHA", "CONTATO": ""},
    {"CLIENTE": "SABOR TRADICIONAL", "CONTATO": ""},
    {"CLIENTE": "RANCHO PORTUGUÊS", "CONTATO": ""},
    {"CLIENTE": "LAR FABIANO DE CRISTO", "CONTATO": ""},
]

lista_base_equipamentos = [
    "ADEGAS", 
    "AR CONDICIONADO SPLIT PAREDE (HI-WALL)", 
    "AR CONDICIONADO SPLIT PISO TETO (SPACE)", 
    "AR CONDICIONADO SPLIT CASSETE", 
    "AR CONDICIONADO SPLIT DUTADO", 
    "AR CONDICIONADO CENTRAL (SELF)", 
    "AR CONDICIONADO DE JANELA (ACJ)",
    "AR CONDICIONADO PORTÁTIL (PINGUINO)", 
    "BALCÃO DO AÇOUGUE", 
    "BALCÃO DE LATICÍNEOS", 
    "BALCÃO DE IOGURTE", 
    "BALCÃO DE BANDEJA AUTO ATENDIMENTO", 
    "BALCÃO DE FLV", 
    "BALCÃO ILHA DE CONGELADOS", 
    "BALCÃO ILHA PLUG-IN", 
    "BALCÃO PLUG-IN DE COZINHA", 
    "BEBEDOURO SIMPLES", 
    "BEBEDOURO COMERCIAL 20 LITROS", 
    "BEBEDOURO COMERCIAL 50 LITROS", 
    "CAMARA DE CONGELAMENTO TÚNEL", 
    "CAMARA DE CONGELADOS",
    "CAMARA DE RESFRIADOS",
    "CAMARA DE RESFRIADOS PRESUNTARIA", 
    "CAMARA DE RESFRIADOS CARNE", 
    "CAMARA DE LATICÍNEOS", 
    "CAMARA DE SALGADOS", 
    "CAMARA DE PEIXES FRESCOS", 
    "CAMARA DE PEIXES CONGELADOS", 
    "CAMARA DE CARCAÇA BOVINA",
    "CAMARA DO AÇOUGUE", 
    "CAMARA DE CARCAÇA SUINA", 
    "CAMARA DE IMPRÓPRIOS", 
    "CAMARA DE LIXO", 
    "CAMARA DE FLV", 
    "CAMARA DE GELO", 
    "CAMARA DA PADARIA",
    "CAMARA DE OSSO",
    "CORREDOR TENDAL",
    "EXPEDIÇÃO",
    "CONDENSADOR REMOTO", 
    "UNIDADE CONDENSADORA", 
    "CONTAINER-REFRIGERADO", 
    "CHOPEIRAS", 
    "GELADEIRA COMERCIAL DUAS/QUATRO PORTAS DE INOX", 
    "GELADEIRA CLIMÁTICA PARA PÃO", 
    "SALA DE PREPARO DE ALIMENTOS", 
    "SALA DE DESOSSA",
    "SALA DE PORCIONADOS CARNES", 
    "SALA DE PORCIONADOS FRANGO",
    "SALA DE EMBALAGEM DE CARNE SECA",
    "SALGA",
    "VITRINE EXPOSITORA DE CONGELADOS", 
    "VITRINE EXPOSITORA DE BEBIDAS", 
    "TORTEIRAS GIRATÓRIAS"
]
equipamentos_iniciais = [{"EQUIPAMENTO": item} for item in lista_base_equipamentos]

colunas = [
    "O.S. NUMERO",
    "CLIENTE",
    "CONTATO",
    "DATA DE ABERTURA",
    "DATA DE ATENDIMENTO",
    "HORA DE ENTRADA",
    "HORA DE SAÍDA",
    "EQUIPAMENTO",
    "PROBLEMA",
    "PARECER TECNICO",
    "PECAS USADAS",
    "PECAS NECESSARIAS",
    "EQUIPAMENTO FUNCIONANDO?",
    "TECNICO",
    "FOTOS"
]

if caminho.exists():
    resumo_de_atendimento = pd.read_csv(caminho, sep=";", encoding="utf-8-sig")
else:
    resumo_de_atendimento = pd.DataFrame(columns=colunas)

# --- INÍCIO DA BARRA LATERAL ---
st.sidebar.write("# FORTH REFRIGERAÇÃO")
st.sidebar.write("### RESUMO DE ATENDIMENTO")

# 1. CLIENTES
if caminho_clientes.exists():
    df_clientes = pd.read_csv(caminho_clientes, sep=";", encoding="utf-8-sig").fillna("")
else:
    df_clientes = pd.DataFrame(dados_iniciais)
    df_clientes.to_csv(caminho_clientes, index=False, sep=";", encoding="utf-8-sig")

lista_clientes = sorted(df_clientes["CLIENTE"].unique().tolist())
cliente = st.sidebar.selectbox("CLIENTE", [""] + lista_clientes)

contato_atual = ""
if cliente:
    filtro = df_clientes.loc[df_clientes["CLIENTE"] == cliente, "CONTATO"]
    if not filtro.empty:
        contato_atual = str(filtro.values[0])

contato = st.sidebar.text_input("CONTATO", value=contato_atual, placeholder="Nome / Telefone")
if cliente and contato != contato_atual:
    if st.sidebar.button("💾 Atualizar Contato deste Cliente"):
        df_clientes.loc[df_clientes["CLIENTE"] == cliente, "CONTATO"] = contato
        df_clientes.to_csv(caminho_clientes, index=False, sep=";", encoding="utf-8-sig")
        st.sidebar.success("Contato atualizado!")
        st.rerun()

with st.sidebar.expander("➕ Adicionar Novo Cliente / Contato"):
    novo_cliente = st.text_input("Nome do Novo Cliente").strip().upper()
    novo_contato = st.text_input("Contato do Novo Cliente").strip()
    if st.button("Salvar Novo Cadastro"):
        if novo_cliente and novo_cliente not in lista_clientes:
            nova_linha = pd.DataFrame([{"CLIENTE": novo_cliente, "CONTATO": novo_contato}])
            df_clientes = pd.concat([df_clientes, nova_linha], ignore_index=True)
            df_clientes.to_csv(caminho_clientes, index=False, sep=";", encoding="utf-8-sig")
            st.success(f"{novo_cliente} cadastrado!")
            st.rerun()
        elif novo_cliente in lista_clientes:
            st.warning("Cliente já existe. Selecione ele acima para alterar o contato.")

# 2. DADOS DA O.S. (NÚMERO, DATAS E HORAS)
numero = st.sidebar.number_input("NUMERO DA O.S.", step=1)
data_abertura = st.sidebar.date_input("DATA DE ABERTURA", format="DD/MM/YYYY")
data_atendimento = st.sidebar.date_input("DATA DE ATENDIMENTO", format="DD/MM/YYYY")
hora_entrada = st.sidebar.time_input("HORA DE ENTRADA", value="now")
hora_saida = st.sidebar.time_input("HORA DE SAÍDA", value=None)

# 3. EQUIPAMENTOS (AGORA NO LUGAR CERTO E SEM CAMPO DUPLICADO!)
if caminho_equipamentos.exists():
    df_equipamentos = pd.read_csv(caminho_equipamentos, sep=";", encoding="utf-8-sig").fillna("")
else:
    df_equipamentos = pd.DataFrame(equipamentos_iniciais)
    df_equipamentos.to_csv(caminho_equipamentos, index=False, sep=";", encoding="utf-8-sig")

lista_equipamentos = sorted(df_equipamentos["EQUIPAMENTO"].unique().tolist())
# Controla quantos campos de equipamento estão visíveis na tela
if "qtd_equipamentos" not in st.session_state:
    st.session_state.qtd_equipamentos = 1

equipamentos_selecionados = []
for i in range(st.session_state.qtd_equipamentos):
    rotulo = "EQUIPAMENTO" if st.session_state.qtd_equipamentos == 1 else f"EQUIPAMENTO {i + 1}"
    eq = st.sidebar.selectbox(rotulo, [""] + lista_equipamentos, key=f"eq_select_{i}")
    if eq:
        equipamentos_selecionados.append(eq)

# Botões para adicionar ou remover caixas de equipamento sob demanda
col_add, col_rem = st.sidebar.columns(2)
if col_add.button("➕ Mais Eq.", use_container_width=True):
    st.session_state.qtd_equipamentos += 1
    st.rerun()

if st.session_state.qtd_equipamentos > 1:
    if col_rem.button("➖ Remover", use_container_width=True):
        st.session_state.qtd_equipamentos -= 1
        st.rerun()

# Junta todos os equipamentos escolhidos em um único texto para salvar no CSV e no PDF
equipamento = ", ".join(equipamentos_selecionados)


with st.sidebar.expander("➕ Adicionar Novo Equipamento"):
    novo_equipamento = st.text_input("Nome do Novo Equipamento").strip().upper()
    if st.button("Salvar Equipamento"):
        if novo_equipamento and novo_equipamento not in lista_equipamentos:
            nova_linha_eq = pd.DataFrame([{"EQUIPAMENTO": novo_equipamento}])
            df_equipamentos = pd.concat([df_equipamentos, nova_linha_eq], ignore_index=True)
            df_equipamentos.to_csv(caminho_equipamentos, index=False, sep=";", encoding="utf-8-sig")
            st.success(f"{novo_equipamento} cadastrado!")
            st.rerun()
        elif novo_equipamento in lista_equipamentos:
            st.warning("Esse equipamento já está na lista.")

# 4. RESTANTE DOS CAMPOS TÉCNICOS
problema = st.sidebar.text_area("PROBLEMA")
parecer_tecnico = st.sidebar.text_area("PARECER TÉCNICO")
pecas_usadas = st.sidebar.text_area("PEÇAS USADAS")
pecas_necessarias = st.sidebar.text_area("PEÇAS NECESSÁRIAS")
funcionando = st.sidebar.selectbox("EQUIPAMENTO FUNCIONANDO?", ["SIM", "NÃO", "PARCIALMENTE"])
tecnico_responsavel = st.sidebar.selectbox("TÉCNICO RESPONSÁVEL", ["", "ALEXANDRE", "CAROLINA", "IGOR", "MOISÉS", "WALLACE"])
fotos = st.sidebar.file_uploader("FOTOS DO ATENDIMENTO", accept_multiple_files=True, type=["png", "jpg", "jpeg"])

# --- BOTÃO PARA SALVAR ATENDIMENTO ---
if st.sidebar.button("💾 Salvar Atendimento", type="primary", use_container_width=True):
    if not cliente or not equipamento:
        st.sidebar.error("⚠️ Preencha pelo menos o Cliente e o Equipamento!")
    else:
        # 1. Salva as fotos em uma pasta "fotos_os"
        pasta_fotos = Path(__file__).parent / "fotos_os"
        pasta_fotos.mkdir(exist_ok=True)

        ############################## ALTERAÇÃO ########################
        nomes_fotos = []
        if fotos:
            for idx, foto in enumerate(fotos, start=1):
                extensao = Path(foto.name).suffix.lower()  # pega .jpg ou .png
                nome_arquivo = f"OS_{numero}_foto{idx}{extensao}"
                caminho_foto = pasta_fotos / nome_arquivo
                with open(caminho_foto, "wb") as f:
                    f.write(foto.getbuffer())
                nomes_fotos.append(nome_arquivo)



        # 2. Monta a nova linha de dados
        nova_os = pd.DataFrame([{
            "O.S. NUMERO": numero,
            "CLIENTE": cliente,
            "CONTATO": contato,
            "DATA DE ABERTURA": data_abertura.strftime("%d/%m/%Y"),
            "DATA DE ATENDIMENTO": data_atendimento.strftime("%d/%m/%Y"),
            "HORA DE ENTRADA": hora_entrada.strftime("%H:%M") if hora_entrada else "",
            "HORA DE SAÍDA": hora_saida.strftime("%H:%M") if hora_saida else "",
            "EQUIPAMENTO": equipamento,
            "PROBLEMA": problema,
            "PARECER TECNICO": parecer_tecnico,
            "PECAS USADAS": pecas_usadas,
            "PECAS NECESSARIAS": pecas_necessarias,
            "EQUIPAMENTO FUNCIONANDO?": funcionando,
            "TECNICO": tecnico_responsavel,
            "FOTOS": ", ".join(nomes_fotos)
        }])

        # 3. Adiciona ao CSV e recarrega a tela
        resumo_de_atendimento = pd.concat([resumo_de_atendimento, nova_os], ignore_index=True)
        resumo_de_atendimento.to_csv(caminho, index=False, sep=";", encoding="utf-8-sig")
        st.sidebar.success("✅ Atendimento salvo com sucesso!")
        st.rerun()

# --- TELA PRINCIPAL (DASHBOARD E TABELA) ---
st.title("📋 Painel de Atendimentos - Forth Refrigeração")

if resumo_de_atendimento.empty:
    st.info("Nenhum atendimento registrado ainda. Use a barra lateral para cadastrar a primeira O.S.")
else:
    # Métricas rápidas no topo
    col1, col2, col3 = st.columns(3)
    col1.metric("Total de O.S.", len(resumo_de_atendimento))
    col2.metric("Funcionando (SIM)", (resumo_de_atendimento["EQUIPAMENTO FUNCIONANDO?"] == "SIM").sum())
    col3.metric("Pendentes (NÃO / PARCIAL)", (resumo_de_atendimento["EQUIPAMENTO FUNCIONANDO?"] != "SIM").sum())

    st.divider()

    # Gráfico simples usando o Plotly que você importou
        # Gráfico de barras por cliente
    df_cliente = resumo_de_atendimento[resumo_de_atendimento["CLIENTE"] != ""]["CLIENTE"].value_counts().reset_index()
    df_cliente.columns = ["CLIENTE", "QUANTIDADE"]

    fig_cliente = px.bar(
        df_cliente,
        x="CLIENTE",
        y="QUANTIDADE",
        title="Chamados por Cliente",
        text_auto=True,
        color="CLIENTE"
    )
    st.plotly_chart(fig_cliente, use_container_width=True)

    # Tabela com os registros
    st.subheader("Histórico de Ordens de Serviço")
    st.dataframe(resumo_de_atendimento, use_container_width=True)
    st.divider()
    st.subheader("📄 Gerar PDF da Ordem de Serviço")


    # Cria uma lista legível para selecionar a O.S.
    opcoes_os = [
        f"O.S. {row['O.S. NUMERO']} - {row['CLIENTE']} ({row['DATA DE ATENDIMENTO']})"
        for _, row in resumo_de_atendimento.iterrows()
    ]

    os_selecionada = st.selectbox("Selecione o atendimento para gerar o PDF:", opcoes_os)

    if os_selecionada:
        indice = opcoes_os.index(os_selecionada)
        dados_linha = resumo_de_atendimento.iloc[indice].fillna("")
        pasta_fotos = Path(__file__).parent / "fotos_os"

        pdf_bytes = gerar_pdf_os(dados_linha, pasta_fotos)

        st.download_button(
            label="⬇️ Baixar Ordem de Serviço em PDF",
            data=pdf_bytes,
            file_name=f"OS_{dados_linha['O.S. NUMERO']}_{dados_linha['CLIENTE']}.pdf",
            mime="application/pdf",
            type="primary"
        )
