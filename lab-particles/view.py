from tkinter import *
from model import * 
import time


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
        gravitational_force(timestep,particles,150)
        collision(timestep,particles,50000000)
        test_spring.apply_springforce(timestep)

        #Springs check if they should "Capture" any particles
        test_spring.capture_particles(particles)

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