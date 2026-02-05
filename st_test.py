import streamlit as st
import st_view as stv

with st.expander("Streamlit example"):
    stv.main()

with st.expander("Clear fields problem solved!!"):
    text = st.empty()
    button = st.button("Test")
    button_clicks = 0
    if button:
        button_clicks += 1
        text.text_input("Input: ", key=f"input_{button_clicks}", autocomplete="")
    else:
        if "input_1" not in st.session_state:
            st.session_state["input_1"] = ""
        text.text_input("Input: ", key="input", value=st.session_state.input_1)


