#!/usr/bin/env python3
import sys
sys.path.insert(0, '/home/fasedaff/ies/simulator')

from state import GameState
from events import load_events
from engine import process_event
from ai_advisor import AIAdvisor
from config import get_event_cycle_info, get_phase_info

state = GameState()
events = load_events()
advisor = AIAdvisor()

print("=== SIMULADOR DE NEGOCIOS v2.0 - TEST AUTOMATICO ===\n")
print(f"Empresa: Test Company")
print(f"Eventos cargados: {len(events)}")
print(f"Estado inicial: {state.get_variables()}")
print(f"Salud inicial: {state.get_health_score()}/100\n")

current_phase = 0

for i, event in enumerate(events, 1):
    if event.phase != current_phase:
        current_phase = event.phase
        phase_info = get_phase_info(current_phase)
        print(f"\n=== {phase_info['name']} ===")
        print(f"{phase_info['description']}\n")
    
    cycle_info = get_event_cycle_info(event.cycle)
    print(f"--- Evento {i}/{len(events)}: {event.title} ---")
    print(f"Ciclo: {event.cycle} | Fase: {event.phase} | Categoria: {event.category}")
    print(f"Modo IA: {event.ai_mode}")
    print(f"Descripcion: {event.description}")
    print(f"Opciones:")
    for j, opt in enumerate(event.options, 1):
        print(f"  {j}. {opt.text}")
    
    choice_idx = i % len(event.options)
    option_id = event.options[choice_idx].id
    state_before = state.model_copy()
    state, option = process_event(state, event, option_id)
    
    if option.sets_flag:
        state.add_flag(option.sets_flag)
    
    print(f"Decision: {option.text}")
    print(f"Resultado: {option.outcome}")
    print(f"Flag establecida: {option.sets_flag}")
    print(f"Salud despues: {state.get_health_score()}/100 - {state.get_health_label()}")
    print(f"Pregunta reflexiva: {event.reflection_question}")
    print()

print("=== TEST COMPLETADO ===")
print(f"Salud final: {state.get_health_score()}/100 - {state.get_health_label()}")
print(f"Flags acumuladas: {state.flags}")
