from manim import *
import numpy as np
import sympy as sp
import random


def make_parametric_func(point1, point2):
  return ParametricFunction(
      lambda t: point1 + t * (point2 - point1),
      t_range=[0, 1],
      color=GREEN
  )


def get_mirror_coordinates(point1, point2):
  x = sp.symbols('x', real=True)
  x1, y1 = point1
  x2, y2 = point2
  mirror_y1 = max(y1, y2) + 1
  mirror_y2 = min(y1, y2) - 1
  distance_y1_1 = sp.sqrt((x - x1)**2 + (mirror_y1 - y1)**2)
  distance_y1_2 = sp.sqrt((x - x2)**2 + (mirror_y1 - y2)**2)

  distance_y2_1 = sp.sqrt((x - x1)**2 + (mirror_y2 - y1)**2)
  distance_y2_2 = sp.sqrt((x - x2)**2 + (mirror_y2 - y2)**2)

  D_top = distance_y1_1 + distance_y1_2
  y_top = mirror_y1

  D_bottom = distance_y2_1 + distance_y2_2
  y_bottom = mirror_y2
  # y_bottom = 0

  # if (distance_y1_1 + distance_y1_2) < (distance_y2_1 + distance_y2_2):

  dD_topdx = sp.diff(D_top, x)
  solution_top = sp.solve(sp.Eq(dD_topdx, 0), x)

  dD_bottomdx = sp.diff(D_bottom, x)
  solution_bottom = sp.solve(sp.Eq(dD_bottomdx, 0), x)

  # if (distance_y1_1.subs(x, solution_top[0]) + distance_y1_2.subs(x, solution_top[0])) < \
  # (distance_y2_1.subs(x, solution_bottom[0]) + distance_y2_2.subs(x, solution_bottom[0])):
  # return D_top, np.array([float(solution_top[0]), y_top])

  # elif (distance_y1_1.subs(x, solution_top[0]) + distance_y1_2.subs(x, solution_top[0])) == \
  # (distance_y2_1.subs(x, solution_bottom[0]) + distance_y2_2.subs(x, solution_bottom[0])):
  # return random.choice([(D_top, np.array([float(solution_top[0]), y_top])), (D_bottom, np.array([float(solution_bottom[0]), y_bottom]))])

  return D_bottom, np.array([float(solution_bottom[0]), y_bottom]), sp.Eq(dD_bottomdx, 0)


class ThreePointReflection(Scene):
  def construct(self):
    axes = Axes(
        x_range=[-20, 20, 1],  # min, max, step
        y_range=[-10, 10, 1],
        x_length=10,
        y_length=5,
        tips=False,
        axis_config={"include_ticks": True, "tick_size": 0.1},
    )
    self.play(Create(axes))

    input_x1, input_y1 = int(input("Enter x1: ")), int(input("Enter y1: "))
    input_x2, input_y2 = int(input("Enter x2: ")), int(input("Enter y2: "))
    p1 = np.array([input_x1, input_y1])
    p3 = np.array([input_x2, input_y2])

    mirror_coordinates = get_mirror_coordinates(p1, p3)
    equation = mirror_coordinates[0]
    mirror = mirror_coordinates[1]

    mirror_rect = Rectangle(width=0.6, height=0.02, color=BLUE, fill_opacity=1)
    mirror_rect.move_to(axes.c2p(*mirror))
    mirror_rect.shift(DOWN * (mirror_rect.height / 2))

    direction = mirror - p1
    angle = np.arctan2(direction[1], direction[0])
    laser_rect = Rectangle(width=0.6, height=0.1, color=BLACK, fill_opacity=1)
    laser_rect.set_stroke(color=GREEN, width=4)
    laser_rect.move_to(axes.c2p(*p1))
    # laser_rect.move_to(axes.c2p(*p1) - axes.c2p(*mirror) - axes.c2p(*p1) /
    # np.linalg.norm(direction) * (laser_rect.height / 2))
    laser_rect.move_to(
        axes.c2p(*p1) -
        ((axes.c2p(*mirror) - axes.c2p(*p1)) /
         np.linalg.norm(axes.c2p(*mirror) - axes.c2p(*p1)))
        * (laser_rect.width / 2)
    )
    laser_rect.rotate(angle)

    dot1 = Dot(axes.c2p(*p1), color=GREEN)
    dot2 = Dot(axes.c2p(*mirror), color=BLUE)
    dot3 = Dot(axes.c2p(*p3))
    dot3.set_fill(color=RED)
    dot3.set_stroke(color=GREEN, width=4)

    text1 = Text(
        f"Laser X = {p1[0]:.2f}\nLaser Y = {p1[1]:.2f}", color=GREEN, font_size=18)
    text2 = Text(
        f"Mirror X = {mirror[0]:.2f}\nMirror Y = {mirror[1]:.2f}", color=BLUE, font_size=18)
    text3 = Text(
        f"Destination X = {p3[0]:.2f}\nDestination Y = {p3[1]:.2f}", color=GREEN, font_size=18)

    text1.to_corner(UL)
    text3.next_to(text1, RIGHT, aligned_edge=UP)

    equation_latex = MathTex(str(sp.latex(equation)), font_size=26, color=BLUE)
    equation_latex.next_to(text1, DOWN, aligned_edge=LEFT)

    eq_derivative = MathTex(
        str(sp.latex(mirror_coordinates[2])), font_size=26, color=BLUE)
    eq_derivative.next_to(equation_latex, DOWN, aligned_edge=LEFT)

    text2.next_to(eq_derivative, DOWN, aligned_edge=LEFT)

    ray1 = make_parametric_func(axes.c2p(*p1), axes.c2p(*mirror))
    ray2 = make_parametric_func(axes.c2p(*mirror), axes.c2p(*p3))

    line_length1 = np.linalg.norm(axes.c2p(*mirror)-axes.c2p(*p1))
    line_length2 = np.linalg.norm(axes.c2p(*p3)-axes.c2p(*mirror))

    self.play(Write(text1), run_time=0.8)
    self.play(Transform(text1.copy(), laser_rect), run_time=1.2)

    # self.play(Write(text2), run_time=0.8)
    # self.play(Create(dot2), run_time=0.8)

    self.play(Write(text3), run_time=0.8)
    self.play(Transform(text3.copy(), dot3), run_time=1.2)

    self.play(Write(equation_latex), run_time=0.8)
    self.play(Transform(equation_latex.copy(), eq_derivative), run_time=1.2)

    self.play(Transform(eq_derivative.copy(), text2))

    self.play(Transform(text2.copy(), mirror_rect), run_time=1.2)

    self.play(Create(ray1, rate_func=linear), run_time=line_length1/5)
    self.play(Create(ray2, rate_func=linear), run_time=line_length2/5)

    self.wait()
