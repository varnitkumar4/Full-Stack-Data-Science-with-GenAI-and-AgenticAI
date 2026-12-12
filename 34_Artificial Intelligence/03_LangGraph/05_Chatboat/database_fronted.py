import streamlit as st
from Tools_backend import chatbot , retrieve_all_threads
from langchain_core.messages import HumanMessage ,AIMessage
import uuid                                          # use for dynamic thread id

# -------------------------------------------- utility Function ----------------------------------------------------------------------

def generate_thread_id():
    thread_id = uuid.uuid4() # to generate random thred_id
    return thread_id

def reset_chat():
    thread_id = generate_thread_id()  # to generate new thread id
    st.session_state['thread_id'] = thread_id # save into session state
    add_thread(st.session_state['thread_id'])  # new chat list add karne ke liye 
    st.session_state['message_history'] = []  # clear all message history for new chat

def add_thread(thread_id):
    if thread_id not in st.session_state['chat_thread']:
        st.session_state['chat_thread'].append(thread_id)

def load_conversation(thread_id):
    state = chatbot.get_state(
        config={'configurable': {'thread_id': thread_id}}
    )

    return state.values.get('messages', [])

# -------------------------------------------- Session setup --------------------------------------------------------------------------

if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []

# for thread_id
if 'thread_id' not in st.session_state:
    st.session_state['thread_id'] = generate_thread_id()  # function call jise random thread_id generate hoga

if 'chat_thread' not in st.session_state:
    st.session_state['chat_thread'] = retrieve_all_threads()

add_thread(st.session_state['thread_id'])
# -------------------------------------------- Sidebar UI -----------------------------------------------------------------------------

st.sidebar.title('LangGraph Chatbot')

if st.sidebar.button('New Chat'):
    reset_chat()

st.sidebar.header('My Conversation')

for thread_id in st.session_state['chat_thread'][::-1]: # reverse kar rhe hai taki new conversation upar dikhe
    if st.sidebar.button(str(thread_id)): # to show all in conversation
        st.session_state['thread_id'] = thread_id 
        messages = load_conversation(thread_id)

        temp_messages = []

        for msg in messages:
            if isinstance(msg, HumanMessage):
                role='user'
            else:
                role='assistant'
            temp_messages. append({'role': role, 'content' : msg.content})
        st.session_state['message_history'] = temp_messages

# --------------------------------------------- Main UI -------------------------------------------------------------------------------

# loading the conversation history 
for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.text(message['content'])

user_input = st.chat_input('Type here')

if user_input:

    # add message to message_history
    st.session_state['message_history'].append({'role':'user','content':user_input})
    with st.chat_message('user'):
        st.text(user_input)

    

    #CONFIG = {'configurable': {'thread_id': st.session_state['thread_id']}}

    CONFIG = {
            "configurable": {"thread_id": st.session_state["thread_id"]},
            "metadata": {
                "thread_id": st.session_state["thread_id"]},   # add to trance in lagsmith
            "run_name": "chat_turn",

            }


    with st.chat_message("assistant"):
        def ai_only_stream():
            for message_chunk, metadata in chatbot.stream(
                {"messages": [HumanMessage(content=user_input)]},
                config=CONFIG,
                stream_mode="messages"
            ):
                if isinstance(message_chunk, AIMessage):
                    # yield only assistant tokens
                    yield message_chunk.content

        ai_message = st.write_stream(ai_only_stream())

    st.session_state['message_history'].append({'role': 'assistant', 'content': ai_message})