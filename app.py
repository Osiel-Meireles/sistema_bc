import streamlit as st

st.title("Sistema de precificação de crochet")
st.header("Insira os dados abaixo:")

if 'custo_material' not in st.session_state:
    st.session_state.custo_material = 0.0
if 'custo_mao_obra' not in st.session_state:
    st.session_state.custo_mao_obra = 0.0


st.markdown("##### Valor do material")

col1, col2 = st.columns(2)

with col1:
    valor_novelo = st.number_input("Preço do novelo (R$)", min_value=0.0, format="%.2f")
    peso_novelo = st.number_input("Peso do novelo (g)", min_value=0.1, format="%.2f", help="Use um valor maior que 0")
with col2:
    peso_utilizado = st.number_input("Peso utilizado na peça (g)", min_value=0.0, format="%.2f")
    valor_acessorios = st.number_input("Valor dos acessórios (R$)", min_value=0.0, format="%.2f")

confirmar_material = st.button("Calcular e Salvar Custo do Material")

if confirmar_material:

    if peso_novelo > 0:
        custo_calculado = (valor_novelo / peso_novelo) * peso_utilizado + valor_acessorios
        st.session_state.custo_material = custo_calculado
    else:
        st.session_state.custo_material = valor_acessorios
        

if st.session_state.custo_material > 0:
    st.success(f"Custo do material salvo: R$ {st.session_state.custo_material:.2f}")


st.divider()

st.markdown("\n##### Valor da Mão de Obra")

col3, col4 = st.columns(2)

with col3:
    salario_estimado = st.number_input("Salário estimado (R$)", min_value=0.0, format="%.2f")
    horas_trabalhadas_mes = st.number_input("Horas trabalhadas por mês", min_value=0.1, format="%.2f", help="Use um valor maior que 0")
with col4:
    horas_trabalho_peca = st.number_input("Horas gastas na peça", min_value=0.0, format="%.2f")
    
confirmar_horas_trabalho = st.button("Calcular e Salvar Custo da Mão de Obra")

if confirmar_horas_trabalho:
    if horas_trabalhadas_mes > 0:
        custo_calculado = (salario_estimado / horas_trabalhadas_mes) * horas_trabalho_peca
        st.session_state.custo_mao_obra = custo_calculado
    else:
        st.session_state.custo_mao_obra = 0.0


if st.session_state.custo_mao_obra > 0:
    st.success(f"Custo da mão de obra salvo: R$ {st.session_state.custo_mao_obra:.2f}")


st.divider()


st.header("Resumo dos Custos")


custo_direto = st.session_state.custo_material + st.session_state.custo_mao_obra

st.markdown(f"**Custo do Material:** R$ {st.session_state.custo_material:.2f}")
st.markdown(f"**Custo da Mão de Obra:** R$ {st.session_state.custo_mao_obra:.2f}")
st.markdown("---")
st.markdown(f"### Custo Direto da Peça: R$ {custo_direto:.2f}")