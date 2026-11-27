# Storyboard — The Gradient: Direction of Steepest Increase

**Learning objective:** By the end, the viewer can interpret the gradient as a vector of partial derivatives, explain its relationship to level curves, and calculate the steepest direction and rate for a simple surface.

| Scene | Purpose | Visual and mathematical plan |
|---|---|---|
| 1. Hook / context | Motivate the question: which way is uphill fastest? | Title over concentric contour rings and a marked point; introduce the hill-climbing question. |
| 2. Concept introduction | Define the function and gradient notation. | Reveal `∇f(x,y) = (f_x, f_y)`; color-code the x and y partial derivatives and explain what is held fixed. |
| 3. Visual intuition | Build geometric understanding before calculation. | Draw elliptical level curves of `f(x,y)=x²+2y²`; place a point, draw its gradient arrow, and show a contour tangent perpendicular to the gradient. |
| 4. Worked example | Calculate every step at `P=(1,1)`. | Differentiate to obtain `(2x,4y)`, substitute to get `(2,4)`, animate horizontal and vertical components assembling into the gradient, move a point along the resulting direction, normalize to get `(1/√5,2/√5)`, then calculate the maximum directional rate `2√5`. |
| 5. Interpretation | Explain why the direction is steepest. | Derive `Dᵤf=∇f·u=||∇f||cosθ` for unit `u`; compare aligned, perpendicular, and opposite directions. |
| 6. Summary & credits | Reinforce the key ideas and provide attribution. | Recap the vector, perpendicularity, steepest-ascent direction and rate; list the function, project source, and AI assistance disclosure. |

## Production notes

- Landscape 16:9 animation; render at 1920×1080 for final delivery.
- Animation source: `gradient_animation.py` (Manim Community Edition).
- Narration timing and text: `narration_script.txt`.
- Approximate lesson runtime: 4:37, paced for the supplied 4:31 narration with a short closing-credit hold.
- AI assistance disclosure for the project documentation: AI was used to help draft the narration and animation code; the student should verify the mathematics and be able to explain the work independently.
- Mathematical check: for `f=x²+2y²`, `∇f=(2x,4y)`, hence `∇f(1,1)=(2,4)`, `||(2,4)||=2√5`, and the normalized direction is `(1/√5,2/√5)`. The directional derivative in that direction is `2√5`.
