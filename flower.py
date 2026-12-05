import math as m
import random as r
import turtle as t

# Screen setup
SCALE = 110
s = t.Screen()
s.setup(650, 750)
s.bgcolor("#050002")
s.title("3D Particle Flower")
s.tracer(0)

p = t.Turtle()
p.hideturtle()
p.penup()


# Parametric rose/flower curve (6 petals)
def flower_petal(u):
  # r = cos(k * u) creates k petals when k is odd, or 2k petals when k is even
  petal_shape = 0.35 + 1.25 * abs(m.cos(3 * u))
  x = petal_shape * m.cos(u)
  y = petal_shape * m.sin(u) + 0.45  # Shifted up slightly to make room for stem
  return x, y


pts = []

# 1. Generate Flower Petals (2,200 particles)
for _ in range(2200):
  u = r.uniform(0, 2 * m.pi)
  fx, fy = flower_petal(u)
  rad = m.sqrt(r.random())
  x = fx * rad
  y = fy * rad
  # Slight cup-like 3D curve for the petals
  z = (0.6 * (1 - rad) + 0.25 * (rad**2)) * r.uniform(-1, 1)
  pts.append((x, y, z, "petal"))

# 2. Generate Glowing Flower Core / Stamen (450 particles)
for _ in range(450):
  u = r.uniform(0, 2 * m.pi)
  rad = 0.28 * m.sqrt(r.random())
  x = rad * m.cos(u)
  y = rad * m.sin(u) + 0.45
  z = 0.28 * m.sqrt(max(0, 1 - (rad / 0.28) ** 2)) * r.uniform(-1, 1)
  pts.append((x, y, z, "core"))

# 3. Generate Stem & Leaves (450 particles)
for _ in range(450):
  # Vertical stem from y = 0.35 down to y = -2.1
  sy = r.uniform(-2.1, 0.35)
  sx = 0.05 * m.sin(sy * 2) + r.uniform(-0.04, 0.04)
  sz = r.uniform(-0.04, 0.04)
  pts.append((sx, sy, sz, "stem"))


# Color gradient function matching your image's depth shading
def get_col(f, part):
  f = max(0.0, min(1.0, f))
  if part == "petal":
    # Deep crimson shadow to bright glowing pink/red
    r1, g1, b1 = 70, 0, 15
    r2, g2, b2 = 255, 35, 75
  elif part == "core":
    # Warm amber shadow to bright golden yellow
    r1, g1, b1 = 120, 60, 0
    r2, g2, b2 = 255, 220, 50
  else:  # stem
    # Dark forest green to bright emerald
    r1, g1, b1 = 10, 45, 15
    r2, g2, b2 = 45, 210, 85

  return (
      f"#{int(r1 + (r2 - r1) * f):02x}"
      f"{int(g1 + (g2 - g1) * f):02x}"
      f"{int(b1 + (b2 - b1) * f):02x}"
  )


angle = 0.0


def loop():
  global angle
  p.clear()

  cos_a = m.cos(angle)
  sin_a = m.sin(angle)

  projected = []
  for x, y, z, part in pts:
    # Rotate around the Y-axis for the 3D spinning effect
    rx = x * cos_a - z * sin_a
    rz = x * sin_a + z * cos_a

    # Perspective projection
    depth = 3.5 / (3.5 + rz)
    sx = rx * SCALE * depth
    sy = y * SCALE * depth

    # Brightness based on Z-depth (closer = brighter)
    brightness = (0.8 - rz) / 1.6
    projected.append((rz, sx, sy, depth, brightness, part))

  # Sort back-to-front so front particles overlap back particles properly
  projected.sort(key=lambda item: item[0], reverse=True)

  for rz, sx, sy, depth, brightness, part in projected:
    p.goto(sx, sy)
    dot_size = max(2, int(4.5 * depth))
    p.dot(dot_size, get_col(brightness, part))

  s.update()
  angle += 0.04
  s.ontimer(loop, 20)


loop()
t.done()
