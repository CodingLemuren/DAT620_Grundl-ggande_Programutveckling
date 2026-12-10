import math

class Vec:
	def	__init__(self, x, y):
		self.x = x
		self.y = y

	def	__repr__(self):
		return f"({self.x}, {self.y})"

	def	__rmul__(self, factor):
		x = self.x * factor
		y = self.y * factor
		return Vec(x,y)

	def	__add__(self, other):
		x = self.x + other.x
		y = self.y + other.y
		return Vec(x,y)

	def	__sub__(self, other):
		x = self.x - other.x
		y = self.y - other.y
		return Vec(x,y)

	def norm(self):
		norm = math.sqrt(self.x**2 + self.y**2)
		return norm

	def get_coords(self):
		return self.x, self.y

def dot(u: Vec, v):
	prod = u.x*v.x + u.y*v.y
	return prod



class Particle:
	def __init__(self, mass, position, velocity, radius):
		self.mass = mass
		self.position = position
		self.velocity = velocity
		self.radius = radius
		self.status = True

	def inertial_move(self, dt):
		self.position = (dt*self.velocity + self.position)

	def apply_force(self, dt, f):
			self.velocity = dt*((1/self.mass)*f) + self.velocity

	def bounding_box(self):
		top_left = Vec(self.position.x - self.radius, self.position.y + self.radius)
		bottom_right = Vec(self.position.x + self.radius, self.position.y - self.radius)
		return (top_left, bottom_right)

class Spring:
	def __init__(self, particle_1, particle_2, length_0, k):
		self.particle_1 = particle_1
		self.particle_2 = particle_2
		self.length_0 = length_0
		self.k = k

	def get_spring_length(self):
		x1 = self.particle_1.position
		x2 = self.particle_2.position
		r = (x1-x2).norm()
		return r


	def apply_springforce(self, dt):
		x1 = self.particle_1.position
		x2 = self.particle_2.position
		r = (x1-x2).norm()
		x = r - self.length_0
		force = (-1)*self.k*x*(1/r)*(x1-x2)
		self.particle_1.apply_force(dt, force)
		self.particle_2.apply_force(dt, (-1*force))

	def capture_particles(self, particles):
		x1 = self.particle_1.position
		x2 = self.particle_2.position

		midpoint = (1/2)*(x1 + x2)
		normal_vector = Vec((x1 - x2).y, (-1)*(x1 - x2).x)

		for particle in particles:
			if particle != self.particle_1 and particle != self.particle_2:
				distance_orth = dot(particle.position - midpoint, normal_vector)
				distance_from = (particle.position - midpoint).norm()
				ok_distance_from = (x1-midpoint).norm()
				if abs(distance_orth) <= 0.05 and distance_from < ok_distance_from:
					particle.status = False

		
def gravitational_force(dt, particles, G):
	for particle_1 in particles:
		force = Vec(0,0)
		for particle_2 in particles:
			if particle_1 != particle_2:
				x1 = particle_1.position
				x2 = particle_2.position
				r = (x2-x1).norm()
				f = G*(particle_1.mass*particle_2.mass)/(r**2)
				f_2 = (f/r)*(x2-x1)
				force = force + f_2
		particle_1.apply_force(dt, force)

def collision(dt, particles, k):
	for particle_1 in particles:
		force = Vec(0,0)
		for particle_2 in particles:			
			if particle_1 != particle_2:
				R1 = particle_1.radius
				R2 = particle_2.radius
				x1 = particle_1.position
				x2 = particle_2.position
				r = (x2-x1).norm()
				if r < (R1+R2):
					eigen_v = (1/r)*(x1-x2)
					f = k*(R1 + R2 - r)
					force = force + f*eigen_v
		particle_1.apply_force(dt,force)

def wall_force(dt, particles, k, n, a):
	for particle in particles:
		d = dot(particle.position-a,n)
		force = -1*k*d*n
		if d < 0:
			particle.apply_force(dt, force)

