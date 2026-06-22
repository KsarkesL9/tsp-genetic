import pygad
from config import (
    POPULATION_SIZE,
    NUM_GENERATIONS,
    NUM_PARENTS_MATING,
    PARENT_SELECTION,
    TOURNAMENT_K,
    CROSSOVER_TYPE,
    MUTATION_TYPE,
    MUTATION_PERCENT_GENES,
    MAX_STEPS
)

# Globalne zmienne do monitorowania postępów
avg_fitness_history = []
vis_env = None  

def on_generation(ga_instance):
    # 1. Średnia fitness
    population_fitness = ga_instance.last_generation_fitness
    avg_fitness = sum(population_fitness) / len(population_fitness)
    avg_fitness_history.append(avg_fitness)

    # 2. WIZUALIZACJA NA ŻYWO (co 5 generację)
    if ga_instance.generations_completed % 5 == 0 and vis_env is not None:
        print(f"\n[Podgląd] Generacja {ga_instance.generations_completed}: Testowanie najlepszego agenta...")
        best_policy, _, _ = ga_instance.best_solution()
        play_episode(vis_env, best_policy)

def play_episode(env, policy):
    state, _ = env.reset()
    total_reward = 0
    max_col = 0
    
    for _ in range(MAX_STEPS):
        col = state % 12
        if col > max_col:
            max_col = col
            
        action = int(policy[state])
        next_state, reward, terminated, truncated, _ = env.step(action)
        
        total_reward += reward
        state = next_state
        
        if terminated or truncated:
            if state == 47:
                total_reward += 2.0 
            break
        
        if reward == -100:
            break
            
    fitness = total_reward + (max_col * 0.5)
    return fitness

def start(env, seed_num, visual_env=None):
    global vis_env
    vis_env = visual_env # Przypisujemy środowisko do zmiennej globalnej
    
    num_states = int(env.observation_space.n)
    num_actions = int(env.action_space.n)

    def check_fitness(model, answer, index):
        return play_episode(env, answer)

    ga_obj = pygad.GA(
        num_generations=NUM_GENERATIONS,
        num_parents_mating=NUM_PARENTS_MATING,
        fitness_func=check_fitness,
        sol_per_pop=POPULATION_SIZE,
        num_genes=num_states,
        gene_space=list(range(num_actions)),
        gene_type=int,
        allow_duplicate_genes=True,
        parent_selection_type=PARENT_SELECTION,
        K_tournament=TOURNAMENT_K,
        crossover_type=CROSSOVER_TYPE,
        mutation_type=MUTATION_TYPE,
        mutation_percent_genes=MUTATION_PERCENT_GENES,
        random_seed=seed_num,
        suppress_warnings=True,
        on_generation=on_generation,
        
    )

    ga_obj.run()
    return ga_obj