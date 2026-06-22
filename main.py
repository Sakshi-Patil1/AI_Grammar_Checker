from typing import TypedDict #state madhil key aani tyanche datatype define karayla

from langgraph.graph import StateGraph #langGraph cha main class class graph 
from langgraph.graph import END #graph kuthe samto te mark karayla

from nodes import ( #nodes.py madhun 3 nodes import karto
    check_errors,
    fix_text,
    summarize
)

class GrammarState(TypedDict): #state Schema-graph madhun flow honarya data cha blueprint
    text: str       #yser's oroginal input
    errors: str     #node1 ne shodlelya chuka
    corrected: str  #node2 ne fix kelela text
    summary: str    #node3 ne dileli summary

graph = StateGraph(  #navin graph object banvto, sangto state cha structure GrammaerState aahe
    GrammarState
)

graph.add_node("check_errors",check_errors) #graph madhe nodes add karto(node cha name,function)
graph.add_node("fix_text",fix_text)
graph.add_node("summarize",summarize)

graph.set_entry_point("check_errors") #graph kuthun run honar he sangto

graph.add_edge("check_errors","fix_text") #nodes madhil connections define karto
graph.add_edge("fix_text","summarize")
graph.add_edge("summarize",END)

app = graph.compile() #graph la compila karto=run karnyasathi ready karto

while True:
    user_text = input("\nEnter Text (type 'exit' to quit): ") #terminal madhe user kadun text gheto

    if user_text.lower() == "exit":
        print("bye!")
        break

    result = app.invoke( #Graph start karto initial state sobat
        {
            "text": user_text,
            "errors": "",  #he sagla llm fill karta
            "corrected": "",
            "summary": ""
        }
    )

    print("\nGRAMMAR ERRORS")
    print(result["errors"])

    print("\nCORRECTED TEXT")
    print(result["corrected"])

    print("\nSUMMARY")
    print(result["summary"])