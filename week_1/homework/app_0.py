import streamlit as st

# Define rooms
rooms = {
    'start': {'description': 'You are in a dark room.', 'exits': {'north': 'hall'}},
    'hall': {'description': 'A long hallway.', 'exits': {'south': 'start', 'east': 'end'}},
    'end': {'description': 'You found the treasure!', 'exits': {}}
}

# Initialize session state
if 'current_room' not in st.session_state:
    st.session_state.current_room = 'start'
    st.session_state.message = ""

# Display current room
room = rooms[st.session_state.current_room]
st.title("🧭 Simple Room Navigation")
st.markdown(f"**{room['description']}**")
st.markdown(f"**Exits:** {', '.join(room['exits'].keys())}")

# Input for direction
direction = st.text_input("Which way?", key="direction_input")

# Process movement
if direction:
    direction = direction.lower()
    if direction in room['exits']:
        st.session_state.current_room = room['exits'][direction]
        st.session_state.message = f"You go {direction}."
    else:
        st.session_state.message = "🚫 You can't go that way!"
    st.session_state.direction_input = ""  # Clear input

# Show message
if st.session_state.message:
    st.markdown(f"- {st.session_state.message}")

# Win condition
if st.session_state.current_room == 'end':
    st.markdown("🎉 You Win!")
