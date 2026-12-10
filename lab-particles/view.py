from tkinter import *
from model import * 
import time
# from experiment_game import *

def to_canvas_coords(canvas, u):
    canvas_u = (canvas.winfo_reqheight()/20)*(u)
    canvas_u.y = (-1)*canvas_u.y + (canvas.winfo_reqheight()/2)
    canvas_u.x = canvas_u.x + (canvas.winfo_reqwidth()/2)
    return canvas_u

def move_oval_to(canvas, o, u1,u2):
    u1_canvas = to_canvas_coords(canvas, u1)
    u2_canvas = to_canvas_coords(canvas, u2)
    canvas.coords(o, u1_canvas.x, u1_canvas.y, u2_canvas.x, u2_canvas.y)

def create_oval(canvas, particle, color):
    o = canvas.create_oval(0,0,0,0, fill=color)
    move_oval_to(canvas, o, particle.bounding_box()[0], particle.bounding_box()[1])
    return o

def create_line(canvas, spring):
    line = canvas.create_line(spring.particle_1.position.x, spring.particle_1.position.y,
                    spring.particle_2.position.x, spring.particle_2.position.y, width=5)
    return line



def simulation_loop(f, timestep, particles):
    ovals = []
    for particle in particles:
        if particle == particles[-2] or particle == particles[-1]:
            ovals.append(create_oval(canvas, particle,"pink"))            
        else:
            ovals.append(create_oval(canvas, particle, "blue"))

    
    test_spring = Spring(particles[-2], particles[-1], 4, 100)
    #line = canvas.create_line(test_spring.particle_1.position.x, test_spring.particle_1.position.y,
    #                   test_spring.particle_2.position.x, test_spring.particle_2.position.y, width=5)
    line = create_line(canvas, test_spring)
    previous_time = time.time()


    while True:

        #Forces are applied
        f(timestep, particles)
        test_spring.apply_springforce(timestep)

        # #Springs check if they should "Capture" any particles
        test_spring.capture_particles(particles)

        # collision(timestep,particles,x)
        # gravitational_force(timestep,particles,150)
        for i, particle in enumerate(particles):
            particle.inertial_move(timestep)
            if not particle.status:
                particles.remove(particle)
                canvas.delete(ovals[i])
                del ovals[i]
            else:
                move_oval_to(canvas, ovals[i], particle.bounding_box()[0],  particle.bounding_box()[1])

        
        
        s1_canvas = to_canvas_coords(canvas, test_spring.particle_1.position)
        s2_canvas = to_canvas_coords(canvas, test_spring.particle_2.position)
        canvas.coords(line, s1_canvas.x, s1_canvas.y, s2_canvas.x, s2_canvas.y)


        current_time = time.time()
        if current_time - previous_time >= (1/30):
            canvas.update()
            previous_time = current_time



root = Tk()
canvas = Canvas(root, bg="white", width=800, height=600)
canvas.pack()


""" for n in range(5):
  particle = Particle(0, Vec(n,n), Vec(0,0), 0.2)
  create_oval(canvas, particle)
  canvas.update()
  time.sleep(1)

input() """
""" vector1 = Vec(-10,10)
vector2 = Vec(2,4)
part_u = Particle(5,vector1,vector2,2)
topl, botr = part_u.bounding_box()
topl_c = to_canvas_coords(canvas, topl)
botr_c = to_canvas_coords(canvas, botr)
oc = canvas.create_oval(topl_c.x,topl_c.y, botr_c.x,botr_c.y, fill="red" )
input()
u1_test = Vec(1,2)
#u2_test = Vec(2,4)
move_oval_to(oc, u1_test, canvas)
input() """

#######################################
### NB. Task 9 is done in model.py. ###
#######################################

# Task (10/12): Define a new function 
    

# Task (11/12): Define a new function 

# Task (12/12): Define a function simulation_loop(f, timestep, particles)
