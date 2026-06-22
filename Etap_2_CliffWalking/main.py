import sys
import gym_env
from config import SEED
from ga import start, play_episode, avg_fitness_history
from plots import draw_chart

def main():
    seed_num = SEED
    
    if len(sys.argv) > 1:
        try:
            seed_num = int(sys.argv[1])
        except Exception:
            pass

    print("Inicjalizacja srodowiska CliffWalking-v0...")
    print("Ziarno RNG: {}".format(seed_num))

    # Inicjalizacja srodowiska bez renderowania (do szybkiego treningu)
    env = gym_env.get_env()
    env.action_space.seed(seed_num) 

    vis_env = gym_env.get_env(render_mode="human")

    # Uruchomienie ewolucji
    my_ga = start(env, seed_num, vis_env)


    # Wyniki
    result = my_ga.best_solution()
    best_policy = result[0]
    best_fitness = result[1]

    print("\n--- WYNIKI TRENINGU ---")
    print("Najlepsza nagroda (Fitness): {}".format(int(best_fitness)))

    # Pokazanie wykresu
    draw_chart(avg_fitness_history)

if __name__ == "__main__":
    main()