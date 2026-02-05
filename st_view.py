import streamlit as st
from caltech_stochastic_sim import RandomWalk


def walk_data():
    st.slider(label="Probability value", min_value=0.00, max_value=1.00, step=0.01, key="p_value")
    st.text_input("Number of steps: ", key="n_events", autocomplete="")
    st.text_input("Number of simulations: ", key="n_simulations", autocomplete="")

    conditions = st.segmented_control(label="Starting position",
                                      selection_mode="single",
                                      options=["Single", "Interval"],
                                      default="Single",
                                      key="initial_conditions")
    if conditions == "Single":
        st.text_input("Initial condition: ", key="initial_position")
    elif conditions == "Interval":
        coli_1, coli_2 = st.columns(2)
        with coli_1:
            st.text_input("Lower: ", key="init_a")
        with coli_2:
            st.text_input("Upper: ", key="init_b")

    boundaries = st.segmented_control(label="Boundaries",
                                      selection_mode="single",
                                      options=["None", "Symmetric", "Non-Symmetric"],
                                      default="None",
                                      key="boundary")

    if boundaries == "Symmetric":
        st.text_input("Boundary: ", key="sym_boundary")
    elif boundaries == "Non-Symmetric":
        colb_1, colb_2 = st.columns(2)
        with colb_1:
            st.text_input("Lower: ", key="lower_bound")
        with colb_2:
            st.text_input("Upper: ", key="upper_bound")


def reset_session_state():
    for key in st.session_state.keys():
        del st.session_state[key]


def calibrate_data():

    try:
        st.session_state["walk_API"]["p_value"] = st.session_state["p_value"]

        if st.session_state["n_events"] != "":
            st.session_state["walk_API"]["n_events"] = int(st.session_state["n_events"])
        else:
            st.session_state["walk_API"]["n_events"] = 100

        if st.session_state["n_simulations"] != "":
            st.session_state["walk_API"]["n_simulations"] = int(st.session_state["n_simulations"])
        else:
            st.session_state["walk_API"]["n_simulations"] = 100

        if st.session_state["initial_conditions"] == "Single" and st.session_state["initial_position"] != "":
            st.session_state["walk_API"]["initial_conditions"] = float(st.session_state["initial_position"])
        elif st.session_state["initial_conditions"] == "Interval" and st.session_state["init_a"] != "" and st.session_state["init_b"] != "":
            st.session_state["walk_API"]["initial_conditions"] = (float(st.session_state["init_a"]), float(st.session_state["init_b"]))
        else:
            st.session_state["walk_API"]["initial_conditions"] = 0

        if st.session_state["boundary"] == "None":
            st.session_state["walk_API"]["boundary"] = None
        elif st.session_state["boundary"] == "Symmetric":
            st.session_state["walk_API"]["boundary"] = float(st.session_state["sym_boundary"])
        elif st.session_state["boundary"] == "Non-Symmetric":
            st.session_state["walk_API"]["boundary"] = (float(st.session_state["lower_bound"]), float(st.session_state["upper_bound"]))

        walk_dict = st.session_state["walk_API"]
        st.session_state["walk"] = RandomWalk(p_value=walk_dict["p_value"],
                                              n_events=walk_dict["n_events"],
                                              n_simulations=walk_dict["n_simulations"],
                                              initial_conditions=walk_dict["initial_conditions"],
                                              boundary=walk_dict["boundary"])

    except ValueError:
        st.info("Make sure that all lower bounds are less than upper bounds, and that values entered are integers or floats.")
        st.button("Back", on_click=reset_session_state)


def main():
    # Page construction
    st.set_page_config(layout="wide")

    if "walk_API" not in st.session_state:
        st.session_state["walk_API"] = {
            "p_value": 0.5,
            "n_events": 100,
            "n_simulations": 100,
            "initial_conditions": 0,
            "boundary": None,
        }

    if "show_mean" not in st.session_state:
        st.session_state["show_mean"] = False

    if "walk" not in st.session_state:
        st.session_state["walk"] = RandomWalk(p_value=0.5,
                                              n_events=100,
                                              n_simulations=100,
                                              initial_conditions=0,
                                              boundary=None)

    col1, col2 = st.columns(2)

    with col1:
        walk_data()

    walk = st.session_state["walk"]
    fig, ax = walk.plot_process(plot_mean_pos=st.session_state["show_mean"], return_obj=True)

    with col2.container():
        st.pyplot(fig=fig)
        buttons = st.columns(3)
        with buttons[0].container(horizontal_alignment="center", vertical_alignment="center"):
            st.toggle(label="Show mean", key="show_mean")
        with buttons[1].container(horizontal_alignment="center", vertical_alignment="center"):
            st.button(label="Update", on_click=calibrate_data)
        with buttons[2].container(horizontal_alignment="center", vertical_alignment="center"):
            st.button(label="Reset", on_click=reset_session_state)


if __name__ == "__main__":
    main()