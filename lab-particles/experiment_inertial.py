#Experiment_inertial.py is a visual display of how particles move around with gravity, collisions,
#walls to keep the particles inside the graphical window and springs between two of the particles

from view import *
import math

n = 20
particles = []
for i in range(n):
    theta = i*2*math.pi/n
    u = Vec(math.cos(theta),math.sin(theta))
    pos = 10 * u
    vel = -1 * u 
    particles.append(Particle(1,pos,vel,0.5))

def combined_walls(dt, particles):
    k = 150

    a = [Vec(-1,0), Vec(0,1), Vec(1,0),  Vec(0,-1)]
    n = [Vec(1,0),  Vec(0,-1), Vec(-1,0), Vec(0,1)]

    for i in range(4):
        wall_force(dt, particles, k, n[i], a[i])



simulation_loop(combined_walls, 0.00005, particles, "inertial")
