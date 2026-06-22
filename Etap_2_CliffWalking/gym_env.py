import gymnasium as gym

def get_env(render_mode=None):
    # Inicjalizacja klasycznego srodowiska Cliff Walking
    return gym.make("CliffWalking-v0", render_mode=render_mode)