import streamlit as st

def text_adventure():
    """A text adventure game: Quest for the Lost Artifact, adapted for Streamlit"""
    st.title("🗝️ Quest for the Lost Artifact 🗝️")
    st.write("="*40)
    st.write("You are an explorer seeking the fabled Artifact of Eternity")
    st.write("hidden within the ruins of an ancient citadel.")
    
    # Initialize session state with default values
    if 'initialized' not in st.session_state:
        st.session_state.initialized = True
        st.session_state.inventory = []
        st.session_state.health = 100
        st.session_state.artifact_unlocked = False
        st.session_state.current_room = 'start'
        st.session_state.game_over = False
        st.session_state.output = []
        st.session_state.last_command = ""
    
    # Rooms dictionary
    rooms = {
        'start': {
            'description': 'You are in a dark room.',
            'exits': {'north': 'hall', 'east': 'garden'},
            'items': ['map'],
            'danger': None
        },
        'hall': {
            'description': "A dimly lit long hallway.",
            'exits': {'south': 'start', 'north': 'end'},
            'items': ['healing_herb'],
            'danger': None
        },
        'garden': {
            'description': "A wild garden with a sparkling spring.",
            'exits': {'west': 'start'},
            'items': ['rusted_sword'],
            'danger': 25  # damage taken from trap
        },
        'end': {
            'description': "A sacred shrine glowing faintly. The Artifact of Eternity is locked behind a magical barrier!",
            'exits': {'south': 'hall'},
            'items': ['artifact'],
            'danger': None
        }
    }
    
    def show_status():
        """Display current game status"""
        st.write(f"\n{'='*40}")
        st.write(f"**Health**: {st.session_state.health} | **Room**: {st.session_state.current_room.upper()}")
        st.write(f"**Inventory**: {st.session_state.inventory if st.session_state.inventory else 'Empty'}")
        st.write(f"{'='*40}")
    
    def describe_room():
        """Describe the current room"""
        room = rooms[st.session_state.current_room]
        if st.session_state.current_room == 'end':
            if st.session_state.artifact_unlocked:
                st.write("\nA sacred shrine glowing faintly. The magical barrier is broken, and the Artifact of Eternity is accessible!")
            else:
                st.write(f"\n{room['description']}")
        else:
            st.write(f"\n{room['description']}")
        
        if room['items']:
            st.write(f"You see: {', '.join(room['items'])}")
        
        exits = list(room['exits'].keys())
        st.write(f"Exits: {', '.join(exits)}")
    
    def append_output(message):
        """Append message to output log"""
        st.session_state.output.append(message)
        st.write(message)
    
    # Display current state
    if not st.session_state.game_over:
        show_status()
        describe_room()
        
        # Check for danger
        if rooms[st.session_state.current_room]['danger']:
            damage = rooms[st.session_state.current_room]['danger']
            st.session_state.health -= damage
            append_output(f"\n⚠️ A trap springs! You take {damage} damage!")
            if st.session_state.health <= 0:
                append_output("\n💀 You have fallen in the citadel! Game Over.")
                st.session_state.game_over = True
        
        # Check win condition
        if 'artifact' in st.session_state.inventory:
            append_output("\n🎉 CONGRATULATIONS! You found the Artifact of Eternity!")
            append_output("You are now a legendary explorer! 🎉")
            st.session_state.game_over = True
    
    # Display output log
    st.write("**Game Log:**")
    for message in st.session_state.output:
        st.write(message)
    
    # Input form for actions
    if not st.session_state.game_over:
        st.write("\n**What do you do?**")
        st.write("Commands: go [direction], take [item], use [item], quit")
        command = st.text_input("Enter your command:", value=st.session_state.last_command, key="command_input")
        
        if st.button("Submit"):
            if command:
                action = command.lower().split()
                st.session_state.last_command = command  # Update last command
                
                if action[0] == 'quit':
                    append_output("Thanks for playing!")
                    st.session_state.game_over = True
                
                elif action[0] == 'go' and len(action) > 1:
                    direction = action[1]
                    if direction in rooms[st.session_state.current_room]['exits']:
                        st.session_state.current_room = rooms[st.session_state.current_room]['exits'][direction]
                        append_output(f"\nYou go {direction}...")
                        # Force re-render to show new room
                        st.experimental_rerun()
                    else:
                        append_output("You can't go that way!")
                
                elif action[0] == 'take' and len(action) > 1:
                    item = action[1]
                    if item == 'artifact' and st.session_state.current_room == 'end':
                        if not st.session_state.artifact_unlocked:
                            append_output("The artifact is locked behind a magical barrier! You need to use something to break it first.")
                        elif item in rooms[st.session_state.current_room]['items']:
                            st.session_state.inventory.append(item)
                            rooms[st.session_state.current_room]['items'].remove(item)
                            append_output(f"You take the {item}.")
                            append_output("\n🎉 CONGRATULATIONS! You found the Artifact of Eternity!")
                            append_output("You are now a legendary explorer! 🎉")
                            st.session_state.game_over = True
                        else:
                            append_output("That item isn't here.")
                    elif item in rooms[st.session_state.current_room]['items']:
                        st.session_state.inventory.append(item)
                        rooms[st.session_state.current_room]['items'].remove(item)
                        append_output(f"You take the {item}.")
                    else:
                        append_output("That item isn't here.")
                
                elif action[0] == 'use' and len(action) > 1:
                    item = action[1]
                    if item == 'healing_herb' and item in st.session_state.inventory:
                        st.session_state.health = min(100, st.session_state.health + 35)
                        st.session_state.inventory.remove(item)
                        append_output("You use the healing herb and feel revitalized! (+35 health)")
                    elif item == 'map' and item in st.session_state.inventory:
                        append_output("The map reveals a safe path to the shrine in the north! You need the rusted sword to break the barrier and get the artifact.")
                    elif item == 'rusted_sword' and item in st.session_state.inventory:
                        if st.session_state.current_room == 'end':
                            if not st.session_state.artifact_unlocked:
                                st.session_state.artifact_unlocked = True
                                append_output("You swing the rusted sword, breaking the magical barrier! The artifact is now accessible.")
                            else:
                                append_output("You swing the rusted sword, but the barrier is already broken.")
                        else:
                            append_output("You swing the rusted sword. It's the magic sword to break the barrier in the shrine.")
                    else:
                        append_output("You can't use that.")
                
                else:
                    append_output("I don't understand that command.")
    
    # Quit button
    if st.button("Quit Game"):
        append_output("Thanks for playing!")
        st.session_state.game_over = True

# Run the game
if __name__ == "__main__":
    text_adventure()