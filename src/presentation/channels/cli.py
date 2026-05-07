import typer
from ..chatbot.app import app as chatbot_app

cli = typer.Typer()

@cli.command()
def chat(user_id: str = "usuario_demo"):
    """Inicia una sesión de chat con El Boletín"""
    state = {
        "user_id": user_id, 
        "step": "start", 
        "collected_data": {}, 
        "output": ""
    }
    
    # Ejecución del primer nodo
    result = chatbot_app.invoke(state)
    print(result["output"])
    
    # Simulación de input de usuario para la demo
    choice = input("> ")
    state["collected_data"]["choice"] = choice
    
    # Siguiente paso del grafo
    final_state = chatbot_app.invoke(state)
    print(final_state["output"])

@cli.command()
def build_bulletin():
    """Comando ROOT: Ejecuta la digestión Bayesiana (Pyro)"""
    typer.echo("Ejecutando Data Digestor (Modelo Bayesiano)...")
    # Aquí se llamaría a la lógica de engine.py
    typer.echo("Boletín actualizado exitosamente.")

if __name__ == "__main__":
    cli()