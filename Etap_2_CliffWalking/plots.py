import matplotlib.pyplot as plt

def draw_chart(avg_fitness_history):
    plt.figure(figsize=(10, 6))
    plt.plot(avg_fitness_history, label="Średnia Fitness populacji")
    plt.xlabel("Generacja")
    plt.ylabel("Średnia Nagroda")
    plt.title("Ewolucja średniej inteligencji populacji")
    plt.legend()
    plt.grid(True)
    plt.show()