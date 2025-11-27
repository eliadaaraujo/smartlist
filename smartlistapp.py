import streamlit as st
import pandas as pd

st.set_page_config(page_title="SmartList", page_icon="🛒", layout="wide")

st.title("🛒 SmartList")
st.write("Gerencie sua lista de compras, controle seu orçamento e visualize comparações mensais de gastos.")

pagina = st.sidebar.radio("📑 Navegar", ["Cálculo e Orçamento", "Histórico Mensal", "Sobre"])

# PÁGINA 4

if pagina == "Cálculo e Orçamento":
    st.header("💰 Cálculo e Orçamento")
    
    if "itens" not in st.session_state:
        st.session_state.itens = []
    
    if "editando" not in st.session_state:
        st.session_state.editando = None

    st.subheader("➕ Adicionar item")
    
    if st.session_state.editando is not None:
        item_editando = st.session_state.itens[st.session_state.editando]
        nome_default = item_editando["nome"]
        quantidade_default = item_editando["quantidade"]
        preco_default = item_editando["preco"]
        botao_texto = "💾 Salvar Alterações"
    else:
        nome_default = ""
        quantidade_default = 1
        preco_default = 0.0
        botao_texto = "➕ Adicionar Item"

    with st.form("form_itens", clear_on_submit=True):
        col1, col2, col3 = st.columns([3, 1, 1])
        with col1:
            nome = st.text_input("📝 Nome do item", value=nome_default, placeholder="Ex: Arroz, Feijão...")
        with col2:
            quantidade = st.number_input("🔢 Quantidade", min_value=1, step=1, value=quantidade_default)
        with col3:
            preco = st.number_input("💰 Preço (R$)", min_value=0.0, step=0.10, format="%.2f", value=preco_default)

        enviar = st.form_submit_button(botao_texto)

        if enviar and nome:
            if st.session_state.editando is not None:
                idx = st.session_state.editando
                st.session_state.itens[idx] = {"nome": nome, "quantidade": quantidade, "preco": preco}
                st.session_state.editando = None
                st.success("✅ Item atualizado com sucesso!")
                st.rerun()
            else:
                st.session_state.itens.append({"nome": nome, "quantidade": quantidade, "preco": preco})
                st.success("✅ Item adicionado com sucesso!")
                st.rerun()
        elif enviar and not nome:
            st.error("❌ Por favor, digite o nome do item.")

    st.subheader("📋 Itens da Lista")
    
    if len(st.session_state.itens) == 0:
        st.info("📝 Nenhum item registrado. Adicione itens à sua lista acima.")
    else:
        df = pd.DataFrame(st.session_state.itens)
        df.index = range(1, len(df) + 1)
        df["Total Item (R$)"] = df["quantidade"] * df["preco"]
        
        st.dataframe(
            df.style.format({
                "preco": "R$ {:.2f}",
                "Total Item (R$)": "R$ {:.2f}"
            }),
            use_container_width=True
        )

        total_compra = df["Total Item (R$)"].sum()
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🧮 Total da Compra")
            st.metric(label="Valor Total", value=f"R$ {total_compra:.2f}")
        
        with col2:
            st.subheader("🎯 Controle de Orçamento")
            orcamento = st.number_input("Informe seu orçamento (R$):", min_value=0.0, step=1.0, key="orcamento_input")
            
            if orcamento > 0:
                diferenca = orcamento - total_compra
                if diferenca >= 0:
                    st.success(f"✅ Dentro do orçamento! Sobram R$ {diferenca:.2f}")
                else:
                    st.error(f"❌ Orçamento ultrapassado! Faltam R$ {-diferenca:.2f}")

        st.markdown("---")
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🗑️ Limpar Todos os Itens", type="secondary"):
                st.session_state.itens = []
                st.session_state.editando = None
                st.warning("🗑️ Todos os itens foram removidos.")
                st.rerun()
        
        with col2:
            if st.session_state.editando is not None:
                if st.button("❌ Cancelar Edição"):
                    st.session_state.editando = None
                    st.info("✏️ Edição cancelada.")
                    st.rerun()

# PÁGINA 5

elif pagina == "Histórico Mensal":
    st.header("📅 Histórico Mensal")
    
    if "historico_mensal" not in st.session_state:
        st.session_state.historico_mensal = {}

    meses_opcoes = [
        "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
        "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"
    ]

    st.subheader("💾 Registrar Gasto Mensal")
    
    with st.form("form_registro"):
        col1, col2, col3 = st.columns([2, 1, 1])
        
        with col1:
            mes = st.selectbox("📅 Selecione o mês:", meses_opcoes)
        with col2:
            valor = st.number_input("💰 Total gasto (R$)", min_value=0.0, step=1.0, format="%.2f")
        with col3:
            st.write("")
            st.write("")
            enviar = st.form_submit_button("💾 Registrar Mês")

        if enviar and mes:
            if mes in st.session_state.historico_mensal:
                st.warning(f"⚠️ Mês de {mes} já registrado. Atualizando valor...")
            st.session_state.historico_mensal[mes] = valor
            st.success(f"✅ Gasto de {mes} registrado: R$ {valor:.2f}")
            st.rerun()

    st.subheader("📊 Histórico Registrado")
    
    if len(st.session_state.historico_mensal) == 0:
        st.info("📝 Nenhum mês registrado. Use o formulário acima para registrar seus gastos mensais.")
    else:
        for i, (mes, valor) in enumerate(st.session_state.historico_mensal.items(), 1):
            col1, col2, col3 = st.columns([1, 3, 1])
            with col1:
                st.write(f"{i}.")
            with col2:
                st.write(f"{mes}")
            with col3:
                st.write(f"R$ {valor:.2f}")
        
        st.metric(
            label="💰 Média de Gastos", 
            value=f"R$ {sum(st.session_state.historico_mensal.values()) / len(st.session_state.historico_mensal):.2f}"
        )

    if len(st.session_state.historico_mensal) >= 2:
        st.subheader("📈 Comparação Entre Meses")
        
        meses_registrados = list(st.session_state.historico_mensal.keys())
        
        col1, col2 = st.columns(2)
        with col1:
            mes1 = st.selectbox("📅 Primeiro mês:", meses_registrados, key="mes1")
        with col2:
            mes2 = st.selectbox("📅 Segundo mês:", meses_registrados, key="mes2")

        if mes1 != mes2:
            valor1 = st.session_state.historico_mensal[mes1]
            valor2 = st.session_state.historico_mensal[mes2]
            diferenca = valor2 - valor1
            percentual = (diferenca / valor1) * 100 if valor1 > 0 else 0

            st.markdown("---")
            st.subheader("📊 Resultado da Comparação")
            
            col1, col2 = st.columns(2)
            with col1:
                st.metric(label=f"{mes1}", value=f"R$ {valor1:.2f}")
            with col2:
                st.metric(label=f"{mes2}", value=f"R$ {valor2:.2f}", delta=f"{diferenca:.2f} ({percentual:+.1f}%)")
            
            if diferenca > 0:
                st.error(f"📈 {mes2} teve R$ {diferenca:.2f} a mais que {mes1} ({percentual:+.1f}%)")
            elif diferenca < 0:
                st.success(f"📉 {mes2} teve R$ {-diferenca:.2f} a menos que {mes1} ({percentual:+.1f}%)")
            else:
                st.info("➡️ Mesmos valores nos dois meses.")
    else:
        st.info("📊 Registre pelo menos dois meses para habilitar a comparação.")

    st.markdown("---")
    if st.button("🗑️ Limpar Todo o Histórico", type="secondary"):
        st.session_state.historico_mensal = {}
        st.session_state.itens = []
        st.session_state.editando = None
        st.warning("🗑️ Histórico mensal e lista de compras foram limpos.")
        st.rerun()


# PÁGINA 6

elif pagina == "Sobre":
    st.header("ℹ️ Sobre o SmartList")

    st.markdown("""
    O **SmartList** é um sistema inteligente desenvolvido para facilitar o controle de compras, 
    acompanhar gastos mensais e melhorar sua organização financeira no dia a dia.  
    """)
    
    st.markdown("---")

    
    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("### 📌 Nome do Projeto")
        st.success("**SmartList – Gerenciador Inteligente de Compras**")

    with c2:
        st.markdown("### 📘 Tema")
        st.info("Organização de compras, orçamento e acompanhamento mensal de gastos.")

    with c3:
        st.markdown("### 🎯 Objetivo Geral")
        st.warning("Facilitar a gestão financeira cotidiana.")

    st.markdown("---")

    
    st.markdown("### 🎯 Objetivos Específicos")
    st.markdown("""
    - Registrar itens de compra  
    - Calcular total automaticamente  
    - Controlar orçamento com alertas  
    - Registrar gastos mensais  
    - Comparar meses entre si  
    - Melhorar educação financeira  
    """)

    st.markdown("---")

    
    colA, colB = st.columns(2)

    with colA:
        st.markdown("### 🛠 Tecnologias Utilizadas")
        st.info("""
        - Python 🐍  
        - Streamlit 🎈  
        - Pandas 📊  
        - Session State 💾  
        """)

    with colB:
        st.markdown("### 👥 Integrantes do Grupo")
        st.success("""
        - Marcelo 👨‍💻  
        - Eliada 👩‍💻  
        - Wellincleiton 👨‍💻  
        """)

    st.markdown("---")

    
    st.markdown("### 🧩 Funcionalidades")
    colX, colY = st.columns(2)

    with colX:
        st.markdown("""
        #### 📋 Lista de Compras  
        - Adição, edição e exclusão  
        - Tabela automática  
        - Cálculo automático  
        
        #### 💰 Orçamento  
        - Definição de limite  
        - Alertas visuais  
        - Diferença calculada  
        """)

    with colY:
        st.markdown("""
        #### 📅 Histórico Mensal  
        - Registro por mês  
        - Comparação entre meses  
        - Análise de variação  
        
        #### 🎨 Interface  
        - Responsiva  
        - Navegação intuitiva  
        - Feedback visual  
        """)

    st.markdown("---")
    st.info("💡 **Dica:** Use o SmartList constantemente para desenvolver bons hábitos financeiros!")

    st.caption("© 2025 SmartList")

