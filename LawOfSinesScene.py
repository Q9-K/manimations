# 运行此脚本: manim -pql LawOfSinesScene.py LawOfSinesScene

from manim import *

class LawOfSinesScene(Scene):
    def construct(self):
        # -----------------------------------------------------------------
        # 1. 设置
        # -----------------------------------------------------------------
        
        # 修复中文显示问题：选择一个你系统上安装了的中文字体
        # 常见的字体: "SimHei", "Microsoft YaHei", "Arial Unicode MS"
        # 如果字体名无效，Manim 可能会报错或无法显示中文。
        CHINESE_FONT = "SimHei" 
        
        # -----------------------------------------------------------------
        # 2. 开场：标题 (约 10 秒)
        # -----------------------------------------------------------------
        
        title = Text("什么是正弦定理？", font=CHINESE_FONT, weight=BOLD, font_size=48)
        
        # 使用 Write 动画（打字效果），总时长约 2 秒
        self.play(Write(title), run_time=2)
        # 暂停 1 秒
        self.wait(1)
        # 渐隐 1 秒
        self.play(FadeOut(title), run_time=1)
        self.wait(1)

        # -----------------------------------------------------------------
        # 3. 引入三角形 (约 25 秒)
        # -----------------------------------------------------------------
        
        # 创建一个三角形
        # 顶点 A, B, C 的坐标
        A_coord = [-3, -1.5, 0]
        B_coord = [3, -1.5, 0]
        C_coord = [1, 2.5, 0]
        
        triangle = Polygon(A_coord, B_coord, C_coord, color=WHITE)
        
        # 创建顶点标签 (MathTex)
        dot_A = Dot(A_coord)
        dot_B = Dot(B_coord)
        dot_C = Dot(C_coord)
        label_A = MathTex("A").next_to(dot_A, DOWN)
        label_B = MathTex("B").next_to(dot_B, DOWN)
        label_C = MathTex("C").next_to(dot_C, UP)
        
        vertices_labels = VGroup(dot_A, dot_B, dot_C, label_A, label_B, label_C)

        # 创建边 (Line)
        line_a = Line(dot_B, dot_C)
        line_b = Line(dot_A, dot_C)
        line_c = Line(dot_A, dot_B)

        # 创建边标签
        label_a = MathTex("a").next_to(line_a, RIGHT, buff=0.3)
        label_b = MathTex("b").next_to(line_b, LEFT, buff=0.3)
        label_c = MathTex("c").next_to(line_c, DOWN, buff=0.3)
        
        sides_labels = VGroup(label_a, label_b, label_c)

        # 创建角 (Angle)
        # 注意：Manim 的 Angle 需要三点或两条线。
        angle_A = Angle(line_c, line_b, radius=0.7, other_angle=False, color=RED)
        label_Angle_A = MathTex("A", color=RED).next_to(angle_A, RIGHT, buff=0.1)
        
        angle_B = Angle(line_c, line_a, radius=0.7, other_angle=True, color=GREEN)
        label_Angle_B = MathTex("B", color=GREEN).next_to(angle_B, LEFT, buff=0.1)
        
        angle_C = Angle(line_a, line_b, radius=0.7, other_angle=False, color=BLUE)
        label_Angle_C = MathTex("C", color=BLUE).next_to(angle_C, UP, buff=0.1)

        angles = VGroup(angle_A, angle_B, angle_C)
        angles_labels = VGroup(label_Angle_A, label_Angle_B, label_Angle_C)

        # 动画：按顺序创建三角形
        self.play(Create(triangle), run_time=1.5)
        self.play(FadeIn(vertices_labels), run_time=2)
        self.wait(1)
        self.play(FadeIn(sides_labels), run_time=2)
        self.wait(1)
        self.play(FadeIn(angles), FadeIn(angles_labels), run_time=2)
        self.wait(2)

        # 将三角形组合并缩小，移动到左侧
        triangle_group = VGroup(
            triangle, vertices_labels, sides_labels, angles, angles_labels
        )
        
        self.play(triangle_group.animate.scale(0.7).to_edge(LEFT, buff=1), run_time=2)
        self.wait(1)

        # -----------------------------------------------------------------
        # 4. 阐述定理 (约 35 秒)
        # -----------------------------------------------------------------
        
        # 定理公式
        law_of_sines_1 = MathTex(
            r"\frac{a}{\sin(A)}", r" = \frac{b}{\sin(B)}", r" = \frac{c}{\sin(C)}"
        ).next_to(triangle_group, RIGHT, buff=1)
        
        # 解释文本
        explanation_1 = Text("边长与其对角的正弦值", font=CHINESE_FONT, font_size=28)
        explanation_2 = Text("的比值相等", font=CHINESE_FONT, font_size=28)
        
        explanation_group = VGroup(explanation_1, explanation_2).arrange(DOWN, buff=0.2)
        explanation_group.next_to(law_of_sines_1, DOWN, buff=0.5)

        # 动画：展示公式
        self.play(Write(law_of_sines_1), run_time=3)
        self.wait(2)
        
        # 动画：展示解释
        self.play(Write(explanation_group), run_time=3)
        self.wait(2)
        
        # 强调第一部分
        self.play(
            Circumscribe(law_of_sines_1[0]),  # 框选 a/sin(A)
            Indicate(label_a),                # 指示 边 a
            Indicate(VGroup(angle_A, label_Angle_A)), # 指示 角 A
            run_time=3
        )
        self.wait(2)

        # 引入 2R (外接圆直径)
        law_of_sines_2 = MathTex(
            r"\frac{a}{\sin(A)} = \frac{b}{\sin(B)} = \frac{c}{\sin(C)}", r" = 2R"
        ).move_to(law_of_sines_1)
        
        explanation_3 = Text("R 为三角形外接圆半径", font=CHINESE_FONT, font_size=28)
        explanation_3.next_to(explanation_group, DOWN, buff=0.5)

        # 动画：变换公式，加入 2R
        self.play(TransformMatchingTex(law_of_sines_1, law_of_sines_2), run_time=2)
        self.wait(1)
        
        # 动画：展示 2R 的解释
        self.play(Write(explanation_3), run_time=2)
        self.wait(3)

        # -----------------------------------------------------------------
        # 5. 总结 (约 15 秒)
        # -----------------------------------------------------------------
        
        # 清理屏幕
        self.play(
            FadeOut(triangle_group),
            FadeOut(explanation_group),
            FadeOut(explanation_3),
            run_time=2
        )
        
        # 将最终公式移动到中心并放大
        final_formula = law_of_sines_2
        self.play(final_formula.animate.move_to(ORIGIN).scale(1.3), run_time=2)
        self.wait(3)
        
        # 结束语
        thanks = Text("感谢观看", font=CHINESE_FONT, font_size=36).next_to(final_formula, DOWN, buff=1)
        self.play(Write(thanks), run_time=1)
        
        # 保持 3 秒
        self.wait(3)
        
        # 渐隐所有
        self.play(FadeOut(final_formula), FadeOut(thanks), run_time=1)
        
        # 总时长约: 10 + 25 + 35 + 15 = 85 秒