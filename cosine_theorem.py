# 无需导入Parallel，直接使用self.play()的多动画并行特性
from manim import Scene, Polygon, Line, Arc, Text, MathTex, Create, Write, Indicate, Transform, FadeOut, RightAngle

class CosineTheoremScene(Scene):
    def construct(self):
        # ---------------------- 1. 引入：展示任意三角形（15秒）----------------------
        A = (-2, 0, 0)
        B = (2, 0, 0)
        C = (0.5, 2, 0)
        triangle = Polygon(A, B, C, fill_opacity=0.2, fill_color=TEAL)
        
        # 标注顶点
        labels = {
            A: Text("A", font_size=24, color=BLACK),
            B: Text("B", font_size=24, color=BLACK),
            C: Text("C", font_size=24, color=BLACK)
        }
        
        # 标注边（a对A，b对B，c对C，颜色区分）
        side_a = Line(B, C, color=RED, stroke_width=4)
        side_b = Line(A, C, color=BLUE, stroke_width=4)
        side_c = Line(A, B, color=GREEN, stroke_width=4)
        side_labels = {
            side_a: MathTex("a", font_size=28, color=RED).next_to(side_a, DOWN, buff=0.1),
            side_b: MathTex("b", font_size=28, color=BLUE).next_to(side_b, LEFT, buff=0.1),
            side_c: MathTex("c", font_size=28, color=GREEN).next_to(side_c, UP, buff=0.1)
        }
        
        # 标注角C（弧线+角度符号）
        angle_C = Arc(
            start_angle=side_b.get_angle(),
            angle=side_a.get_angle() - side_b.get_angle(),
            radius=0.5,
            color=ORANGE,
            stroke_width=3
        ).move_arc_center_to(C)
        angle_label = MathTex("C", font_size=24, color=ORANGE).next_to(angle_C, UP, buff=0.1)
        
        # 关键修改：删除Parallel，直接传多个动画到self.play()，默认并行执行
        self.play(Create(triangle), run_time=0.8)
        # 原Parallel(*[Write(label)...]) → 改为 *[Write(label)...]
        self.play(*[Write(label) for label in labels.values()], run_time=0.5)
        self.play(Create(side_a), Create(side_b), Create(side_c), run_time=0.7)
        # 同理，删除此处Parallel
        self.play(*[Write(label) for label in side_labels.values()], run_time=0.5)
        self.play(Create(angle_C), Write(angle_label), run_time=0.5)
        self.play(Write(Text("任意三角形ABC", font_size=28, color=BLACK).to_edge(UP)), run_time=0.5)
        
        # ---------------------- 2. 核心公式呈现（10秒）----------------------
        theorem = MathTex(
            "c^2 = a^2 + b^2 - 2ab\cos C",
            font_size=40,
            color=BLACK
        ).to_edge(DOWN, buff=1)
        theorem[0][0:2].set_color(GREEN)
        theorem[0][4:6].set_color(RED)
        theorem[0][8:10].set_color(BLUE)
        
        self.play(Write(theorem), run_time=0.8)
        self.play(Indicate(theorem), run_time=0.5)
        
        # ---------------------- 3. 推导过程：投影法（40秒）----------------------
        D = (C[0], 0, 0)
        height = Line(C, D, color=PURPLE, stroke_width=3, stroke_dasharray=[5, 5])
        height_label = MathTex("h", color=PURPLE).next_to(height, RIGHT, buff=0.1)
        
        x = Line(A, D, color=YELLOW, stroke_width=3)
        x_label = MathTex("x", color=YELLOW).next_to(x, UP, buff=0.1)
        cx = Line(D, B, color=YELLOW, stroke_width=3)
        cx_label = MathTex("c-x", color=YELLOW).next_to(cx, UP, buff=0.1)
        
        self.play(Create(height), Write(height_label), run_time=0.7)
        self.play(Create(x), Create(cx), run_time=0.6)
        self.play(Write(x_label), Write(cx_label), run_time=0.5)
        
        eq1 = MathTex("b^2 = x^2 + h^2", font_size=32, color=BLUE).to_edge(RIGHT, buff=1.5).shift(UP)
        eq2 = MathTex("a^2 = (c-x)^2 + h^2", font_size=32, color=RED).next_to(eq1, DOWN, buff=0.8)
        
        self.play(Write(eq1), run_time=0.6)
        self.play(Write(eq2), run_time=0.6)
        self.play(Indicate(eq1), Indicate(side_b), run_time=0.4)
        self.play(Indicate(eq2), Indicate(side_a), run_time=0.4)
        
        eq3 = MathTex("a^2 - b^2 = (c-x)^2 - x^2", font_size=32, color=BLACK).next_to(eq2, DOWN, buff=0.8)
        eq4 = MathTex("a^2 - b^2 = c^2 - 2cx", font_size=32, color=BLACK).next_to(eq3, DOWN, buff=0.8)
        
        self.play(Write(eq3), run_time=0.6)
        self.play(Write(eq4), run_time=0.6)
        self.play(Indicate(eq4), run_time=0.4)
        
        proj = MathTex("x = b\cos C", font_size=32, color=ORANGE).next_to(eq4, DOWN, buff=0.8)
        self.play(Write(proj), run_time=0.6)
        self.play(Indicate(proj), Indicate(angle_C), run_time=0.5)
        
        final_eq = MathTex("a^2 - b^2 = c^2 - 2bc\cos C", font_size=32, color=BLACK).next_to(proj, DOWN, buff=0.8)
        self.play(Write(final_eq), run_time=0.6)
        self.play(Transform(final_eq, theorem.copy().scale(0.8).next_to(proj, DOWN, buff=0.8)), run_time=0.8)
        
        self.play(
            FadeOut(eq1, eq2, eq3, eq4, proj, final_eq, x, cx, x_label, cx_label, height, height_label),
            run_time=0.8
        )
        
        # ---------------------- 4. 特殊情况：直角三角形退化为勾股定理（15秒）----------------------
        self.play(Write(Text("特殊情况：直角三角形（∠C=90°）", font_size=24, color=BLACK).to_edge(UP)), run_time=0.7)
        new_C = (0, 0, 0)
        self.play(Transform(triangle, Polygon(A, B, new_C, fill_opacity=0.2, fill_color=TEAL)), run_time=1)
        self.remove(angle_C, angle_label)
        right_angle = RightAngle(Line(A, new_C), Line(B, new_C), color=ORANGE, stroke_width=3)
        self.play(Create(right_angle), Write(MathTex("90°", color=ORANGE).next_to(right_angle, UP, buff=0.1)), run_time=0.7)
        
        right_theorem = MathTex("c^2 = a^2 + b^2 - 2ab\cos90°", font_size=36, color=BLACK).to_edge(DOWN, buff=1)
        self.play(Transform(theorem, right_theorem), run_time=0.7)
        self.play(Transform(theorem, MathTex("c^2 = a^2 + b^2", font_size=40, color=GREEN).to_edge(DOWN, buff=1)), run_time=0.8)
        self.play(Indicate(theorem), Write(Text("勾股定理！", font_size=24, color=GREEN).next_to(theorem, UP)), run_time=0.5)
        
        # ---------------------- 5. 简单应用：代入计算（15秒）----------------------
        self.play(FadeOut(triangle, right_angle, labels.values(), side_a, side_b, side_c, side_labels.values()), run_time=0.6)
        self.play(Write(Text("应用示例：已知a=3，b=4，∠C=60°，求c", font_size=28, color=BLACK).to_edge(UP)), run_time=0.7)
        
        calc1 = MathTex("c^2 = 3^2 + 4^2 - 2×3×4×\cos60°", font_size=36, color=BLACK).center()
        calc2 = MathTex("c^2 = 9 + 16 - 24×0.5 = 13", font_size=36, color=BLACK).next_to(calc1, DOWN, buff=0.8)
        calc3 = MathTex("c = \sqrt{13} ≈ 3.61", font_size=36, color=BLACK).next_to(calc2, DOWN, buff=0.8)
        
        self.play(Write(calc1), run_time=0.7)
        self.play(Write(calc2), run_time=0.7)
        self.play(Write(calc3), run_time=0.7)
        self.play(Indicate(calc3), run_time=0.5)
        
        # ---------------------- 6. 总结（5秒）----------------------
        self.play(FadeOut(calc1, calc2, calc3), run_time=0.5)
        final_theorem = MathTex("c^2 = a^2 + b^2 - 2ab\cos C", font_size=48, color=BLACK).center()
        summary = Text("余弦定理：任意三角形的边角关系", font_size=32, color=BLACK).to_edge(UP)
        self.play(Write(summary), Write(final_theorem), run_time=0.8)
        self.play(Indicate(final_theorem, scale_factor=1.2), run_time=0.7)
        self.wait(0.5)