import streamlit as st

#------------------------------------- SIDERBAR
st.sidebar.title("Car Future - Aluguel de carros!")

carros = ["porsche", "Chavette", "Opala", "BMW"] 

carro = st.sidebar.selectbox("Escolha seu carro:" , carros)


#----------------------------------------body
st.title("Car future - Aluguel de Carros")

st.image(f'{carro}.png')
st.write(f"Você escolheu o {carro}")

if carro == "porsche" :
    diaria = 600

elif carro == "Chavette":
    diaria = 450

elif carro == "Opala":
    diaria = 500

elif  carro == "BMW":
    diaria = 900

dias = st.text_input(f"Por quantos dias você alugou o {carro}?")
km = st.text_input (f"Quantos km você rodou com o {carro}?")

if st.button("calcular"):
    dias = float(dias)
    km = float (km)

    total = (diaria * dias) + (km*.15)

    st.warning(f"Você alugou o {carro} por {dias} dias e rodou {km}km. O total a pagar é R${total} ")

