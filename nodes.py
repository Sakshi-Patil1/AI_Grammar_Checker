from dotenv import load_dotenv #environment variables load
from langchain_groq import ChatGroq #Groq cha LLM vaprayla ha class import karto
                                    #Groq is a AI inference platform

load_dotenv() #reads .env files, & stores variables at memory

llm = ChatGroq(
    model="llama-3.1-8b-instant" #ek AI model obect banvto, meta cha version 
)

def check_errors(state): #function define (node1)

    text = state["text"] #user ne dilela original data kadhto

#AI la kay vicharaycha te lihito
    prompt = f"""
    Find grammar and spelling mistakes in:

    {text}

    Give only the mistakes found.
    """
    response = llm.invoke(prompt) #AI la prompt pathvto aani ans magto

    return {                            #AI cha answer errors madhe takun 
        "errors": response.content      #state update karto
    }                                   #response.content-->AI ne dilela actual content

def fix_text(state): #node2

    text = state["text"] #user ne dilela original data kadhto

    prompt = f"""
    Correct all grammar and spelling mistakes.
    Keep the original meaning exactly same.
    Do not shorten the text.
    Return only corrected text.
    Text:
    {text}
    """

    response = llm.invoke(prompt)

    return {
        "corrected": response.content #save updated test in corrected
    }


def summarize(state): #node3

    corrected_text = state["corrected"] #corrected data gheto

    prompt = f"""
    Give a short one-line summary of:

    {corrected_text}
    """

    response = llm.invoke(prompt)

    return {
        "summary": response.content
    }