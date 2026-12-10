from view import *
import math

lastPressedKey = 'None'

n = 20
particles = []
for i in range(n):
    theta = i*2*math.pi/n
    u = Vec(math.cos(theta),math.sin(theta))
    pos = 10 * u
    vel = -1 * u 
    particles.append(Particle(1,pos,vel,0.5))

def no_force(dt,particles):
    pass

def combined_walls(dt, particles):
    k = 125
    #left, top, right, bottom
    a = [Vec(-2,0), Vec(0,2), Vec(2,0),  Vec(0,-2)]
    n = [Vec(2,0),  Vec(0,-2), Vec(-2,0), Vec(0,2)]

    """  a_left,n_left = Vec(-8,0), Vec(2,0)
    a_top,n_top = Vec(0,8), Vec(0,-2)
    a_right,n_right = Vec(8,0), Vec(-2,0)
    a_bottom,n_bottom = Vec(0,-8), Vec(0,2) """

    for i in range(4):
        wall_force(dt, particles, k, n[i], a[i])



def move_up(dt, particle):
  acceleration = Vec(0,4000)
  particle.apply_force(dt, acceleration)

def move_down(dt, particle):
  acceleration = Vec(0,-4000)
  particle.apply_force(dt, acceleration) 

def move_left(dt, particle):
  acc = Vec(-4000, 0)
  particle.apply_force(dt, acc)

def move_right(dt, particle):
  acc = Vec(4000, 0)
  particle.apply_force(dt, acc)

def onKey(event):
  global lastPressedKey
  lastPressedKey = event.keysym

def key_handler(dt, particles):
    collision(dt, particles, 50000000)
    combined_walls(dt, particles)
    gravitational_force(dt,particles,150)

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

    if lastPressedKey != 'None':
      if lastPressedKey in right_hand or left_hand:
        if lastPressedKey in right_hand:
          args = (dt, particles[-1])
        elif lastPressedKey in left_hand:
          args = (dt, particles[-2])
        movement[lastPressedKey](*args)

root.bind_all("<Key>", onKey)

simulation_loop(key_handler, 0.00010, particles)


