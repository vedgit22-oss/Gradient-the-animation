"""A six-part, approximately 5.5 minute Manim lesson on the gradient.

Render with: manim -pqh gradient_animation.py GradientStory
For a 1080p render: manim -p -r 1920,1080 gradient_animation.py GradientStory

Requires Manim Community Edition. The animation is silent by design so narration
can be recorded separately and synchronized to the timings in narration_script.txt.
"""

from manim import *
import numpy as np


BG = "#101827"
INK = "#F3F6FA"
MUTED = "#AAB8CA"
CYAN = "#48D6E8"
GOLD = "#FFC857"
PINK = "#FF718D"
GREEN = "#8BE28B"


class GradientStory(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add_ambient_background()
        self.opening()
        self.definition()
        self.contours()
        self.example()
        self.meaning()
        self.summary()

    def add_ambient_background(self):
        """Subtle, continuously moving maths-inspired texture behind all scenes."""
        grid = VGroup()
        for x in np.arange(-7, 7.1, 1):
            grid.add(Line([x, -4.2, 0], [x, 4.2, 0], color=CYAN,
                          stroke_width=.6, stroke_opacity=.055))
        for y in np.arange(-4, 4.1, 1):
            grid.add(Line([-7.2, y, 0], [7.2, y, 0], color=CYAN,
                          stroke_width=.6, stroke_opacity=.055))

        decor = VGroup()
        for center, radii in [([5.85, 2.7, 0], [0.72, 1.08, 1.44]),
                              ([-5.85, -2.7, 0], [0.72, 1.08, 1.44])]:
            for radius in radii:
                decor.add(Circle(radius=radius, color=CYAN, stroke_width=1.1,
                                 stroke_opacity=.07).move_to(center))

        phase = ValueTracker(0)
        phase.add_updater(lambda m, dt: m.increment_value(dt * .42))
        particles = VGroup()
        for center, radius, offset in [([5.85, 2.7, 0], 1.08, 0),
                                       ([-5.85, -2.7, 0], 1.08, PI)]:
            particle = Dot(radius=.045, color=CYAN).set_opacity(.32)
            c, r, o = np.array(center), radius, offset
            def orbit(mob, dt, c=c, r=r, o=o):
                mob.move_to(c + r * np.array([
                    np.cos(phase.get_value() + o),
                    np.sin(phase.get_value() + o), 0]))
            particle.add_updater(orbit)
            particles.add(particle)

        self.add(grid, decor, phase, particles)

    def heading(self, title, subtitle=None):
        previous = getattr(self, "current_heading", None)
        if previous is not None:
            self.play(FadeOut(previous, shift=UP * 0.12), run_time=0.35)
        title_mob = Text(title, font_size=38, weight=BOLD, color=INK).to_edge(UP, buff=0.35)
        self.play(FadeIn(title_mob, shift=DOWN * 0.15), run_time=0.7)
        if subtitle:
            sub = Text(subtitle, font_size=22, color=MUTED).next_to(title_mob, DOWN, buff=0.12)
            self.play(FadeIn(sub), run_time=0.35)
            self.current_heading = VGroup(title_mob, sub)
            return self.current_heading
        self.current_heading = title_mob
        return title_mob

    def opening(self):
        kicker = Text("A VISUAL GUIDE TO MULTIVARIABLE CALCULUS", font_size=20,
                      color=CYAN, weight=BOLD).shift(UP * 2.45)
        title = Text("Which way is uphill?", font_size=58, weight=BOLD, color=INK)
        subtitle = Text("The gradient and the direction of steepest increase",
                        font_size=24, color=MUTED).next_to(title, DOWN, buff=0.3)
        identity = Text("Vedant Patil  •  Batch Turing  •  Lab Lambda  •  URN E25B070905",
                        font_size=19, color=MUTED).to_edge(DOWN, buff=.35)
        self.play(Write(kicker), run_time=1.1)
        self.play(Write(title), run_time=1.7)
        self.play(FadeIn(subtitle, shift=UP * 0.15), FadeIn(identity), run_time=1)
        # A stylized contour target foreshadows the terrain.
        rings = VGroup(*[Circle(radius=r, color=BLUE_E if i % 2 else TEAL_C,
                                stroke_width=3).move_to(DOWN * 0.8 + RIGHT * 4.3)
                          for i, r in enumerate([0.38, 0.72, 1.06, 1.4])]).shift(RIGHT * .7)
        dot = Dot(DOWN * 0.8 + RIGHT * 5.0, color=GOLD, radius=0.09)
        self.play(LaggedStart(*[Create(c) for c in rings], lag_ratio=0.16), FadeIn(dot), run_time=2)
        self.wait(17)
        self.play(FadeOut(VGroup(kicker, title, subtitle, identity, rings, dot)), run_time=0.8)

    def definition(self):
        self.heading("1 · A surface has a slope in every direction",
                     "For a height function z = f(x, y), the gradient collects two partial derivatives.")
        formula = Text("∇f(x, y) = (∂f/∂x,  ∂f/∂y)",
                        color=INK, font_size=43).shift(UP * 0.5)
        self.play(Write(formula), run_time=2)
        xpart = Text("fₓ = ∂f/∂x", color=CYAN, font_size=34).shift(LEFT * 3 + DOWN * 1)
        ypart = Text("fᵧ = ∂f/∂y", color=GOLD, font_size=34).shift(RIGHT * 3 + DOWN * 1)
        self.play(FadeIn(xpart, shift=UP * .2), FadeIn(ypart, shift=UP * .2), run_time=1)
        labels = VGroup(Text("x-direction slope", font_size=22, color=CYAN).next_to(xpart, DOWN, .2),
                        Text("y-direction slope", font_size=22, color=GOLD).next_to(ypart, DOWN, .2))
        self.play(FadeIn(labels), run_time=.6)
        note = Text("At each point, these slopes become the components of one vector.",
                    font_size=25, color=INK).to_edge(DOWN, buff=.6)
        self.play(Write(note), run_time=1.2)
        self.wait(41)
        self.play(FadeOut(VGroup(formula, xpart, ypart, labels, note)), run_time=.7)

    def contours(self):
        self.heading("2 · Read the landscape with contour lines",
                     "Contours join points of equal height; closer lines mean a steeper climb.")
        axes = Axes(x_range=[-3, 3, 1], y_range=[-2, 2, 1], x_length=8.6, y_length=4.4,
                    tips=False, axis_config={"color": MUTED, "stroke_width": 2})
        axes.shift(DOWN * .45 + LEFT * .2)
        xlab = Text("x", font_size=20, color=MUTED).next_to(axes.x_axis, RIGHT, .1)
        ylab = Text("y", font_size=20, color=MUTED).next_to(axes.y_axis, UP, .1)
        contours = VGroup()
        # f(x,y) = x^2 + 2y^2 has elliptical level curves.
        for c in [0.5, 1.2, 2.2, 3.6, 5.4]:
            a, b = np.sqrt(c), np.sqrt(c / 2)
            curve = ParametricFunction(
                lambda t, a=a, b=b: axes.c2p(a * np.cos(t), b * np.sin(t)),
                t_range=[0, TAU], color=BLUE_C, stroke_width=2.5)
            contours.add(curve)
        # A small vector field makes the gradient visible across the whole landscape.
        field = VGroup()
        for x in [-2, -1, 0, 1, 2]:
            for y in [-1, 0, 1]:
                v = np.array([2 * x, 4 * y], dtype=float)
                if np.linalg.norm(v) == 0:
                    continue
                v = v / np.linalg.norm(v)
                field.add(Arrow(axes.c2p(x, y), axes.c2p(x + .22 * v[0], y + .22 * v[1]),
                                color=TEAL_A, stroke_width=2, max_tip_length_to_length_ratio=.35,
                                buff=0))
        point_xy = np.array([1.2, 0.8])
        point = Dot(axes.c2p(*point_xy), color=GOLD, radius=.09)
        grad = np.array([2 * point_xy[0], 4 * point_xy[1]])
        direction = grad / np.linalg.norm(grad)
        arrow = Arrow(axes.c2p(*point_xy), axes.c2p(*(point_xy + 0.85 * direction)),
                      color=GOLD, buff=0, stroke_width=5, max_tip_length_to_length_ratio=.2)
        tangent = np.array([direction[1], -direction[0]])
        perpendicular = Line(axes.c2p(*(point_xy - 0.8 * tangent)),
                             axes.c2p(*(point_xy + 0.8 * tangent)), color=GREEN, stroke_width=3)
        tag = Text("same height", font_size=21, color=GREEN).next_to(perpendicular, UP, .1)
        # Keep labels in a fixed legend so they never collide with the moving arrows.
        legend = VGroup(
            VGroup(Line(ORIGIN, RIGHT * .35, color=GOLD, stroke_width=4),
                   Text("gradient", font_size=19, color=GOLD)).arrange(RIGHT, buff=.12),
            VGroup(Line(ORIGIN, RIGHT * .35, color=GREEN, stroke_width=4),
                   Text("equal-height tangent", font_size=19, color=GREEN)).arrange(RIGHT, buff=.12),
        ).arrange(RIGHT, buff=.55).to_edge(UP, buff=1.35)
        self.play(FadeIn(legend), Create(axes), FadeIn(xlab), FadeIn(ylab), run_time=1.2)
        self.play(LaggedStart(*[Create(c) for c in contours], lag_ratio=.12), run_time=3)
        self.play(LaggedStart(*[GrowArrow(a) for a in field], lag_ratio=.025), run_time=2)
        self.play(FadeIn(point, scale=1.8), GrowArrow(arrow), run_time=1.4)
        self.play(Create(perpendicular), run_time=1)
        # Travel along the contour: position changes while height stays fixed.
        level = point_xy[0]**2 + 2 * point_xy[1]**2
        a, b = np.sqrt(level), np.sqrt(level / 2)
        theta0 = np.arctan2(point_xy[1] / b, point_xy[0] / a)
        travel = ParametricFunction(
            lambda t: axes.c2p(a * np.cos(t), b * np.sin(t)),
            t_range=[theta0, theta0 + TAU], color=GREEN, stroke_width=4)
        traveler = Dot(axes.c2p(*point_xy), color=WHITE, radius=.075)
        self.play(MoveAlongPath(traveler, travel, rate_func=linear), run_time=10)
        self.play(FadeOut(traveler), run_time=.4)
        caption = Text("The gradient crosses a contour at right angles.", font_size=25, color=INK).to_edge(DOWN, .35)
        self.play(Write(caption), run_time=1)
        self.wait(23)
        self.play(FadeOut(VGroup(axes, xlab, ylab, contours, field, point, arrow, perpendicular, legend, caption)), run_time=.8)

    def example(self):
        self.heading("3 · Work one point carefully",
                     "Use f(x, y) = x² + 2y² and start at P = (1, 1).")
        f = Text("f(x, y) = x² + 2y²", color=INK, font_size=39).shift(UP * 1.55)
        parts = VGroup(Text("fₓ = 2x", color=CYAN, font_size=38),
                       Text("fᵧ = 4y", color=GOLD, font_size=38)).arrange(RIGHT, buff=1.1)
        parts.next_to(f, DOWN, .5)
        self.play(Write(f), run_time=1.3)
        self.play(Write(parts), run_time=1.6)
        sub = Text("∇f(1, 1) = (2, 4)", color=GOLD, font_size=45).shift(DOWN * .25)
        self.play(TransformFromCopy(parts, sub), run_time=1.5)
        # Turn the numerical gradient into a visible arrow from the point.
        mini_axes = Axes(x_range=[0, 3, 1], y_range=[0, 5, 1], x_length=2.6, y_length=2.5,
                         tips=True, axis_config={"color": MUTED, "stroke_width": 2}).to_corner(UR, buff=.6)
        mini_dot = Dot(mini_axes.c2p(1, 1), color=GOLD, radius=.07)
        horizontal_component = Arrow(mini_axes.c2p(1, 1), mini_axes.c2p(2, 1),
                                     color=CYAN, buff=0, stroke_width=4)
        vertical_component = Arrow(mini_axes.c2p(2, 1), mini_axes.c2p(2, 3),
                                   color=GREEN, buff=0, stroke_width=4)
        mini_arrow = Arrow(mini_axes.c2p(1, 1), mini_axes.c2p(2, 3), color=GOLD,
                           buff=0, stroke_width=4)
        self.play(Create(mini_axes), FadeIn(mini_dot), run_time=.8)
        self.play(GrowArrow(horizontal_component), run_time=.9)
        self.play(GrowArrow(vertical_component), run_time=.9)
        self.play(GrowArrow(mini_arrow), run_time=1.1)
        moving_point = Dot(mini_axes.c2p(1, 1), color=WHITE, radius=.055)
        self.add(moving_point)
        self.play(MoveAlongPath(moving_point,
                                Line(mini_axes.c2p(1, 1), mini_axes.c2p(2, 3)),
                                rate_func=smooth), run_time=2.5)
        self.play(FadeOut(moving_point), run_time=.3)
        length = Text("|(2, 4)| = √(2² + 4²) = 2√5", color=INK, font_size=34).next_to(sub, DOWN, .4)
        unit = Text("u = (2, 4)/(2√5) = (1/√5, 2/√5)",
                    color=CYAN, font_size=33).next_to(length, DOWN, .38)
        self.play(Write(length), run_time=1.4)
        self.play(Write(unit), run_time=1.5)
        # Directional derivative identity ties the unit direction to the rate.
        rate = Text("Dᵤf = ∇f · u = 2√5", color=GREEN, font_size=38).to_edge(DOWN, .35)
        self.play(Write(rate), run_time=1.4)
        self.wait(49)
        self.play(FadeOut(VGroup(f, parts, sub, length, unit, rate,
                                 mini_axes, mini_dot, mini_arrow,
                                 horizontal_component, vertical_component)), run_time=.8)

    def meaning(self):
        self.heading("4 · Why is this the steepest direction?",
                     "For a unit direction u, the directional derivative is a dot product.")
        identity = Text("Dᵤf = ∇f · u", color=INK, font_size=47).shift(UP * 1.35)
        expand = Text("= |∇f| |u| cos θ",
                      color=CYAN, font_size=40).next_to(identity, DOWN, .35)
        bound = Text("|u| = 1  ⇒  Dᵤf = |∇f| cos θ",
                     color=INK, font_size=33).next_to(expand, DOWN, .45)
        self.play(Write(identity), run_time=1.3)
        self.play(Write(expand), run_time=1.4)
        self.play(Write(bound), run_time=1.4)
        # Rotate a unit direction around the origin to make the angle meaningful.
        compass = Circle(radius=1.0, color=BLUE_D, stroke_width=2).shift(LEFT * 4.2 + DOWN * 1.6)
        origin = Dot(compass.get_center(), color=INK, radius=.045)
        direction_arrow = Arrow(compass.get_center(), compass.get_center() + RIGHT,
                                color=GOLD, buff=0, stroke_width=4)
        self.play(Create(compass), FadeIn(origin), GrowArrow(direction_arrow), run_time=1)
        self.play(Rotate(direction_arrow, angle=PI, about_point=compass.get_center(),
                         rate_func=smooth), run_time=5)
        angles = VGroup(
            Text("θ = 0°:  Dᵤf = |∇f|", color=GREEN, font_size=34),
            Text("θ = 90°:  Dᵤf = 0", color=GOLD, font_size=34),
            Text("θ = 180°:  Dᵤf = −|∇f|", color=PINK, font_size=34),
        ).arrange(DOWN, aligned_edge=LEFT, buff=.24).shift(DOWN * 1.65)
        self.play(LaggedStart(*[FadeIn(a, shift=RIGHT * .2) for a in angles], lag_ratio=.25), run_time=2)
        self.wait(37)
        self.play(FadeOut(VGroup(identity, expand, bound, angles, compass, origin, direction_arrow)), run_time=.8)

    def summary(self):
        self.heading("5 · Take the gradient with you")
        points = VGroup(
            Text("1. The gradient is the vector of partial derivatives.", font_size=28, color=CYAN),
            Text("2. It points perpendicular to the level curve.", font_size=28, color=GOLD),
            Text("3. It points toward the greatest increase; its length is that rate.", font_size=28, color=GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=.45).shift(UP * .3)
        for p in points:
            self.play(FadeIn(p, shift=RIGHT * .2), run_time=.7)
        closing = Text("At a point, the gradient turns local slopes into a direction.",
                       font_size=25, color=INK).to_edge(DOWN, .65)
        self.play(Write(closing), run_time=1.1)
        self.wait(27)
        self.play(FadeOut(VGroup(points, closing, self.current_heading)), run_time=.8)
        credits = VGroup(
            Text("GRADIENT · DIRECTION OF STEEPEST INCREASE", font_size=26, color=CYAN, weight=BOLD),
            Text("Mathematics: f(x, y) = x² + 2y²; worked values derived in this lesson.",
                 font_size=20, color=INK),
            Text("Visuals and animation: original Python / Manim project.", font_size=20, color=INK),
            Text("Sources: course material; standard multivariable calculus definitions.",
                 font_size=19, color=MUTED),
        ).arrange(DOWN, buff=.3).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(m) for m in credits], lag_ratio=.2), run_time=2)
        self.wait(8)
        self.play(FadeOut(credits), run_time=.7)

