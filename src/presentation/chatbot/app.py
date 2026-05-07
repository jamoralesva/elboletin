from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, END
import hashlib

class ChatState(TypedDict):
    user_id: str
    user_hash: str
    step: str
    collected_data: dict
    output: str

def get_hash(text: str):
    return hashlib.sha256(text.encode()).hexdigest()

# --- Nodos del Grafo ---

def welcome_node(state: ChatState):
    user_h = get_hash(state["user_id"])
    return {
        "user_hash": user_h,
        "output": "\n--- EL BOLETÍN ---\n1. Reportar datos\n2. Ver Boletín\nSeleccione una opción: "
    }

def router_node(state: ChatState):
    choice = state["collected_data"].get("choice")
    if choice == "1":
        return "explorador"
    return "consumidor"

def explorador_node(state: ChatState):
    # Lógica simplificada de preguntas secuenciales
    return {"output": "¿En qué lugar/barrio se encuentra?"}

def save_report_node(state: ChatState):
    # Aquí se instanciaría el objeto Reporte y se guardaría en storage.raw_reports
    return {"output": "¡Gracias! Su reporte ha sido registrado. Ha ganado 2 tokens."}

# --- Construcción del Grafo ---

workflow = StateGraph(ChatState)

workflow.add_node("welcome", welcome_node)
workflow.add_node("explorador", explorador_node)
workflow.add_node("save_report", save_report_node)

workflow.set_entry_point("welcome")
workflow.add_conditional_edges("welcome", router_node, {
    "explorador": "explorador",
    "consumidor": END # Por implementar
})
workflow.add_edge("explorador", "save_report")
workflow.add_edge("save_report", END)

app = workflow.compile()