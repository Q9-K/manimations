from manim import *
import numpy as np # 确保导入 numpy

class LawOfCosines(Scene):
    def construct(self):
        
        # --- 修复代码：设置中文支持模板 ---
        chinese_template = TexTemplate(
            tex_compiler="xelatex",
            output_format=".pdf"
        )
        chinese_template.add_to_preamble(r"\usepackage{ctex}")
        
        Tex.set_default(tex_template=chinese_template)
        MathTex.set_default(tex_template=chinese_template)
        # --- 修复代码结束 ---
        
        # 设置主题
        self.camera.background_color = BLACK

        # --- 场景 1: 标题与三角形 (约 10 秒) ---
        title = Tex("余弦定理 (Law of Cosines)", font_size=48).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        # 创建一个特定的三角形以便于证明
        angle_C_val = 70 * DEGREES
        a_len = 6
        b_len = 4
        
        # 顶点
        C_v = ORIGIN
        B_v = RIGHT * a_len
        A_v = np.array([b_len * np.cos(angle_C_val), b_len * np.sin(angle_C_val), 0])
        
        triangle = Polygon(A_v, B_v, C_v, color=WHITE)
        self.play(Create(triangle))

        # 标签
        A_label = Tex("A").next_to(A_v, UP, buff=0.2)
        B_label = Tex("B").next_to(B_v, RIGHT, buff=0.2)
        C_label = Tex("C").next_to(C_v, DOWN, buff=0.2)
        
        a_label = MathTex("a").next_to((B_v + C_v) / 2, DOWN, buff=0.2)
        b_label = MathTex("b").next_to((A_v + C_v) / 2, LEFT, buff=0.2)
        c_label = MathTex("c").next_to((A_v + B_v) / 2, UP, buff=0.2)

        angle_C_arc = Angle(Line(C_v, B_v), Line(C_v, A_v), radius=0.5, other_angle=False)
        angle_C_label = MathTex("C").next_to(angle_C_arc, RIGHT, buff=0.1)

        labels = VGroup(A_label, B_label, C_label, a_label, b_label, c_label, angle_C_label, angle_C_arc)
        self.play(Write(labels), run_time=2)
        self.wait(2)

        # 组合三角形和标签
        tri_group = VGroup(triangle, labels)

        # --- 场景 2: 定理陈述 (约 10 秒) ---
        formula = MathTex("c^2", "=", "a^2", "+", "b^2", "-", "2ab \cos(C)", font_size=48)
        formula.next_to(title, DOWN, buff=0.5).shift(DOWN)
        
        self.play(Write(formula))
        self.wait(1)

        # 高亮
        self.play(Indicate(c_label), Indicate(formula[0]), run_time=1.5)
        self.play(Indicate(a_label), Indicate(formula[2]), run_time=1.5)
        self.play(Indicate(b_label), Indicate(formula[4]), run_time=1.5)
        self.play(Indicate(VGroup(angle_C_label, angle_C_arc)), Indicate(formula[6]), run_time=1.5)
        self.wait(2)

        # --- 场景 3: 证明准备 (约 10 秒) ---
        proof_title = Tex("证明 (Proof)").to_edge(UP)
        self.play(Transform(title, proof_title), FadeOut(formula))
        
        # 将三角形移到左侧
        self.play(tri_group.animate.scale(0.7).to_edge(LEFT, buff=1))

        # 从 A 向 BC (边 'a') 作高
        D_v = np.array([A_v[0], 0, 0])
        altitude = DashedLine(A_v, D_v, color=YELLOW)
        D_label = Tex("D").next_to(D_v, DOWN, buff=0.2)
        
        right_angle = Square(side_length=0.3, color=WHITE).move_to(D_v, aligned_edge=DL)
        
        self.play(Create(altitude), Write(D_label))
        self.play(Create(right_angle))

        # 证明用的标签
        h_label = MathTex("h").next_to((A_v + D_v) / 2, LEFT, buff=0.1)
        x_label = MathTex("x").next_to((D_v + C_v) / 2, DOWN, buff=0.1)
        
        a_minus_x_label = MathTex("a-x").next_to((B_v + D_v) / 2, DOWN, buff=0.1)
        
        self.play(FadeOut(a_label), Write(h_label), Write(x_label), Write(a_minus_x_label))
        self.wait(3)

        # --- 场景 4: 勾股定理 (约 12 秒) ---
        equations_group = VGroup().next_to(tri_group, RIGHT, buff=1).to_edge(UP, buff=2)

        # 直角三角形 ADC
        tri_ADC = Polygon(A_v, D_v, C_v, fill_color=BLUE, fill_opacity=0.3, stroke_width=0)
        eq1_title = Tex("在 $\\triangle ADC$ 中:").set_color(BLUE)
        eq1 = MathTex("b^2 = h^2 + x^2", " (1)").next_to(eq1_title, DOWN, buff=0.3)
        eq_cos = MathTex("x = b \cos(C)", " (2)").next_to(eq1, DOWN, buff=0.3)

        self.play(FadeIn(tri_ADC), Write(eq1_title))
        self.play(Write(eq1))
        self.play(Write(eq_cos))
        self.wait(2)
        self.play(FadeOut(tri_ADC))
        
        VGroup(eq1_title, eq1, eq_cos).move_to(equations_group) # 添加到组中

        # 直角三角形 ADB
        tri_ADB = Polygon(A_v, D_v, B_v, fill_color=GREEN, fill_opacity=0.3, stroke_width=0)
        eq2_title = Tex("在 $\\triangle ADB$ 中:").set_color(GREEN).next_to(eq_cos, DOWN, buff=0.5)
        eq2 = MathTex("c^2 = h^2 + (a-x)^2", " (3)").next_to(eq2_title, DOWN, buff=0.3)
        
        self.play(FadeIn(tri_ADB), Write(eq2_title))
        self.play(Write(eq2))
        self.wait(2)
        self.play(FadeOut(tri_ADB))

        # --- 场景 5: 代数推导 (约 15 秒) ---
        all_eqs = VGroup(eq1_title, eq1, eq_cos, eq2_title, eq2).arrange(DOWN, center=False, aligned_edge=LEFT).next_to(tri_group, RIGHT, buff=1)
        self.play(all_eqs.animate)
        self.wait(1)

        derivation_title = Tex("开始推导:", " (基于公式 3)").next_to(all_eqs, DOWN, buff=0.5)
        line1 = MathTex("c^2 = h^2 + a^2 - 2ax + x^2").next_to(derivation_title, DOWN, buff=0.3)
        self.play(Write(derivation_title))
        
        # --- 错误修复：将 TransformFrom 改为 ReplacementTransform ---
        self.play(ReplacementTransform(eq2.copy(), line1)) # 从 (3) 展开
        
        self.wait(1)

        line2 = MathTex("c^2 = (h^2 + x^2) + a^2 - 2ax").next_to(line1, DOWN, buff=0.3)
        self.play(Write(line2))
        self.wait(1)

        # 替换 (1)
        line3 = MathTex("c^2 = (b^2) + a^2 - 2ax").next_to(line2, DOWN, buff=0.3)
        self.play(Indicate(eq1[0], color=YELLOW), Indicate(line2[0][3:8], color=YELLOW))
        self.wait(1)
        self.play(ReplacementTransform(line2, line3))
        self.wait(1)

        # 替换 (2)
        line4 = MathTex("c^2 = b^2 + a^2 - 2a(b \cos(C))").next_to(line3, DOWN, buff=0.3)
        self.play(Indicate(eq_cos[0], color=YELLOW), Indicate(line3[0][-1], color=YELLOW))
        self.wait(1)
        self.play(ReplacementTransform(line3, line4))
        self.wait(1)
        
        # 最终公式
        line_final = MathTex("c^2 = a^2 + b^2 - 2ab \cos(C)", color=YELLOW).next_to(line4, DOWN, buff=0.5)
        self.play(Write(line_final))
        self.wait(3)

        # --- 场景 6: 总结 (约 5 秒) ---
        self.play(
            FadeOut(tri_group),
            FadeOut(title),
            FadeOut(all_eqs),
            FadeOut(derivation_title),
            FadeOut(line1),
            FadeOut(line4),
            line_final.animate.move_to(ORIGIN).scale(1.5)
        )
        self.wait(3)
        self.play(FadeOut(line_final))