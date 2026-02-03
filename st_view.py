import streamlit as st
from caltech_stochastic_sim import RandomWalk


def random_walk():
    st.slider(label="Probability value", min_value=0.00, max_value=1.00, step=0.01, key="p_value")

    st.text_input("Number of steps: ", key="n_events")
    # if events != "":
    #     st.session_state["n_events"] = int(events)

    simulations = st.text_input("Number of simulations: ")
    if simulations != "":
        st.session_state["n_simulations"] = int(simulations)

    conditions = st.segmented_control(label="Starting position",
                                      selection_mode="single",
                                      options=["Single", "Interval"],
                                      default="Single")
    if conditions == "Single":
        initial_cond = st.text_input("Initial condition: ")
        if initial_cond != "":
            st.session_state["initial_conditions"] = float(initial_cond)
    elif conditions == "Interval":
        coli_1, coli_2 = st.columns(2)
        with coli_1:
            i_lower = st.text_input("Lower: ", key="lower_init")
        with coli_2:
            i_upper = st.text_input("Upper: ", key="upper_init")
        if i_lower != "" and i_upper != "":
            st.session_state["initial_conditions"] = (float(i_lower), float(i_upper))
        else:
            st.session_state["initial_conditions"] = 0

    boundaries = st.segmented_control(label="Boundaries",
                                      selection_mode="single",
                                      options=["None", "Symmetric", "Non-Symmetric"],
                                      default="None")
    if boundaries == "None":
        st.session_state["boundary"] = None
    elif boundaries == "Symmetric":
        bounds = st.text_input("Boundary: ")
        if bounds != "":
            st.session_state["boundary"] = float(bounds)
        else:
            st.session_state["boundary"] = None
    elif boundaries == "Non-Symmetric":
        colb_1, colb_2 = st.columns(2)
        with colb_1:
            lower_b = st.text_input("Lower: ", key="lower_bound")
        with colb_2:
            upper_b = st.text_input("Upper: ", key="upper_bound")
        if lower_b != "" and upper_b != "":
            st.session_state["boundary"] = (float(lower_b), float(upper_b))
        else:
            st.session_state["boundary"] = None


def reset_session_state():
    del st.session_state["p_value"]
    del st.session_state["n_events"]
    del st.session_state["n_simulations"]
    del st.session_state["initial_conditions"]
    del st.session_state["boundary"]
    del st.session_state["upper_bound"]
    del st.session_state["lower_bound"]


st.set_page_config(layout="wide")

if "p_value" not in st.session_state:
    st.session_state["p_value"] = 0.5
if "n_events" not in st.session_state or st.session_state["n_events"] == "":
    st.session_state["n_events"] = 100
if "n_simulations" not in st.session_state or st.session_state["n_simulations"] == "":
    st.session_state["n_simulations"] = 100
if "initial_conditions" not in st.session_state or st.session_state["initial_conditions"] == "" or st.session_state[
    "initial_conditions"] == ("", ""):
    st.session_state["initial_conditions"] = 0
if "boundary" not in st.session_state or st.session_state["boundary"] == "":
    st.session_state["boundary"] = None

col1, col2 = st.columns(2)

with col1:
    random_walk()

try:
    walk = RandomWalk(p_value=st.session_state["p_value"],
                      n_events=st.session_state["n_events"],
                      n_simulations=st.session_state["n_simulations"],
                      initial_conditions=st.session_state["initial_conditions"],
                      boundary=st.session_state["boundary"])
    with col2:
        fig, ax = walk.plot_process(return_obj=True)
        st.pyplot(fig=fig)
        st.button(label="Refresh")
        st.button(label="Reset", on_click=reset_session_state)

except ValueError:
    with col2:
        st.info("Make sure that all lower bounds are less than upper bounds, and that values entered are integers or floats.")

st.session_state