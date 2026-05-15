import streamlit as st

st.title("Simulador HPB")

st.write("Paciente femenino de 42 años con dolor en hipocondrio derecho.")

decision = st.chat_input("Ingrese una decisión")

if decision:
    st.write(f"Decisión tomada: {decision}")

    if "ecografia" in decision.lower():
        st.write("Ecografía: vesícula con paredes engrosadas y litiasis.")

    elif "laboratorio" in decision.lower():
        st.write("Laboratorio: leucocitosis de 14.000.")

    elif "cirugia" in decision.lower():
        st.write("Se decide colecistectomía laparoscópica.")

    else:
        st.write("El paciente continúa estable.")
      
