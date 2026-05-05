
import streamlit as st

# caluculadora de imc
st.title('Calculadora de IMC')
#peso/altura²
altura = st.number_input('Digite sua altura em metros', min_value=0.0)
peso = st.number_input('Digite seu peso em kg', min_value=0.0)
if st.button('Calcular'):
    try:
        imc = peso/(altura**2)

        if imc < 18.5:
            resultado = 'Abaixo do peso'
        elif imc < 25:
            resultado = 'Peso normal'
            st.balloons ()
        elif imc < 30:
            resultado = 'Sobrepeso'
        elif imc < 35:
            resultado = 'Obeso'
        elif imc < 40:
            resultado = 'Obesidade II'
        else:
            resultado = 'Obesidade III'
        if st.button('Calcular'):
            st.info(resultado)
    
    except ZeroDivisionError:
        st.error('A altura deve ser maior que zero')