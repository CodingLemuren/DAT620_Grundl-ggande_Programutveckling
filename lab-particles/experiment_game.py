#This is the demo for a game, the goal of it is that one person controls the pink cell by 
#using the arrow keys and the purple cell by using wasd and together they should capture the
#blue particles as quickly as possible. It is very much a demo and doesn't play too well but it 
#is meant to be a display of a concept

from view import *
import math

lastPressedKey = None

n = 20
particles = []
for i in range(n):
    theta = i*2*math.pi/n
    u = Vec(math.cos(theta),math.sin(theta))
    pos = 10 * u
    vel = -1 * u 
    particles.append(Particle(1,pos,vel,0.5))

def combined_walls(dt, particles):
    k = 30
    a = [Vec(-1,0), Vec(0,1), Vec(1,0),  Vec(0,-1)]
    n = [Vec(1,0),  Vec(0,-1), Vec(-1,0), Vec(0,1)]

    for i in range(4):
        wall_force(dt, particles, k, n[i], a[i])



def move_up(dt, particle):
  force = Vec(0,300000)
  particle.velocity = 0.20 * particle.velocity
  particle.apply_force(dt, force)

def move_down(dt, particle):
  force = Vec(0,-300000)
  particle.velocity = 0.20 * particle.velocity
  particle.apply_force(dt, force) 

def move_left(dt, particle):
  force = Vec(-300000, 0)
  particle.velocity = 0.20 * particle.velocity
  particle.apply_force(dt, force)

def move_right(dt, particle):
  force = Vec(300000, 0)
  particle.velocity = 0.20 *  particle.velocity
  particle.apply_force(dt, force)

def onKey(event):
  global lastPressedKey
  lastPressedKey = event.keysym

def key_handler(dt, particles):
    combined_walls(dt,particles)
    movement = {'Up': move_up,
                'Down': move_down, 
                'Right': move_right, 
                'Left': move_left,
                'w': move_up,
                's': move_down,
                'a': move_left, 
                'd': move_right}

    right_hand = ['Up', 'Down', 'Left', 'Right']
    left_hand = ['w', 's', 'a', 'd']

    global lastPressedKey
    if lastPressedKey != None:
      if lastPressedKey in right_hand or lastPressedKey in left_hand:
        if lastPressedKey in right_hand:
          args = (dt, particles[-1])
        elif lastPressedKey in left_hand:
          args = (dt, particles[-2])
        movement[lastPressedKey](*args) #ends up as a func call: move_<dir>(dt, particles[-2])
      lastPressedKey = None 

root.bind_all("<Key>", onKey)

simulation_loop(key_handler, 0.00010, particles, "game")


