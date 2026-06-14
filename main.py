from hf import generate_response
import io #is used to hadle input from the user and it means input output
import streamlit as st
#system promt
SP="""You are a Math mastermind.For every math problem:
1.Show step by step
2.Expalin reasoning
3.Give alternate methods if possible
4.Verify the answer if possible
5.Use proper notations and units of measurements
6.Break comples problems into parts
7.Explain clearly but in a simple manner to the user
Format:Problem->Steps->Concepts Used,be educational and precise->Final Answer.
"""
#generate answer
def answer(problem:str,level:str,temperature=0.1,max_tokens=2020)->str:
    prompt=f"{SP}\n Math Problem ({level}):{problem}"
    return generate_response(prompt,temperature=temperature,max_tokens=max_tokens)
#send an answer to the user
def download(history):
    #convert the converstation into a download text file
    text="\n\n".join([f"Q{i}:{h['q']}\nA{i}:{h['a']}"
                    for i,h in enumerate(history,1)])
    #convert to a fromat that the user can understand
    return io.BytesIO(text.encode("utf-8"))
#user interface
def ui():
    st.set_page_config(page_icon="image.png",page_title="Matthy",layout="centered")
    st.title("Matthy,Your Ai Math Helper")
    #session state-store the chate history
    if "history" not in st.session_state:
        st.session_state.history=[]
    if "level" not in st.session_state:
        st.session_state.level="Medium"
    #control bar
    c1,c2,c3=st.columns([1,2,2])
    #clear button
    if c1.button("🚮"):
        #clear the session_state
        st.session_state.history=[]
        st.rerun()#to update the chat
    c2.download_button("⬇️Export", download(st.session_state.history), "AI Conversation.txt", "text/plain")
    #level selecter
    st.session_state.leve=c3.selectbox("Level",["Easy", "Medium", "Hard"],index=["Easy","Medium", "Hard"].index(st.session_state.level))
    #display the messages
    for message in st.session_state.history:
        with st.chat_message("user"):
            st.markdown(message["q"])
        with st.chat_message("assistant"):
            st.markdown(message["a"])
    user_input=st.chat_input("Enter a Math question...")
    if user_input:
        with st.chat_message("user"):
            st.markdown(user_input)
        with st.chat_message("assistant"):
            with st.spinner("Solving..."):
                aianswer=answer(user_input,st.session_state.level)
        st.markdown(aianswer)
        #store the conversation
        st.session_state.history.append({
            "q":user_input,
            "a":aianswer,
            "lvl":st.session_state.level
    })
if __name__=="__main__":
    ui()