import numpy as np
import matplotlib.pyplot as plt


def plot_fitness(history):

    plt.figure()

    plt.plot(history)

    plt.xlabel("Epoch")
    plt.ylabel("Best fitness")

    plt.title("Genetic Algorithm Fitness")

    plt.show()


def plot_rastrigin_3d(best_x):

    fig = plt.figure()

    ax = fig.add_subplot(111, projection='3d')

    X = np.linspace(-5.12, 5.12, 100)
    Y = np.linspace(-5.12, 5.12, 100)

    X, Y = np.meshgrid(X, Y)

    Z = 20 + (X**2 - 10*np.cos(2*np.pi*X)) + (Y**2 - 10*np.cos(2*np.pi*Y))

    ax.plot_surface(X, Y, Z, cmap='viridis', alpha=0.8)

    x = best_x[0]
    y = best_x[1]

    z = 20 + (x**2 - 10*np.cos(2*np.pi*x)) + (y**2 - 10*np.cos(2*np.pi*y))

    ax.scatter(x, y, z, color='red', s=100)

    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_zlabel("f(x,y)")

    plt.title("Rastrigin Function + GA Solution")

    plt.show()