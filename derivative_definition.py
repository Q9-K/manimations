from manim import *
import numpy as np

# 配置中文字体和XeLaTeX编译
class ChineseTexTemplate(TexTemplate):
    def __init__(self):
        super().__init__()
        self.tex_compiler = "xelatex"
        self.preamble = r"""
            \usepackage{ctex}
            \usepackage{amsmath}
            \usepackage{amssymb}
            \setmainfont{SimHei}  % 黑体（可替换为Microsoft YaHei、FangSong等）
            \setsansfont{Microsoft YaHei}
        """

# 主动画场景
class DerivativeDefinition(Scene):
    def construct(self):
        # 初始化中文Tex模板
        self.tex_template = ChineseTexTemplate()
        
        # ---------------------- 第一部分：引入导数的几何意义 ----------------------
        title = Tex("导数的定义", fontsize=48, tex_template=self.tex_template)
        subtitle = Tex("从切线斜率到瞬时变化率", fontsize=32, color=BLUE, tex_template=self.tex_template)
        subtitle.next_to(title, DOWN, buff=0.5)
        
        self.play(Write(title), FadeIn(subtitle))
        self.wait(2)
        self.play(FadeOut(title), FadeOut(subtitle))
        
        # 绘制坐标系和函数曲线（以f(x)=x²为例，简单直观）
        axes = Axes(
            x_range=[-1, 3], y_range=[-1, 5],
            axis_config={"include_tip": True, "numbers_to_exclude": [0]},
            x_axis_label=Tex("$x$", tex_template=self.tex_template),
            y_axis_label=Tex("$y$", tex_template=self.tex_template)
        )
        labels = axes.get_axis_labels()
        func = axes.plot(lambda x: x**2, color=RED, label="$f(x)=x^2$")
        func_label = axes.get_graph_label(func, label_position=UP)
        
        self.play(Create(axes), Create(labels))
        self.play(Create(func), Write(func_label))
        self.wait(1)
        
        # 标记定点P(1,1)
        p_point = axes.coords_to_point(1, 1)
        p_label = Tex("$P(1,1)$", tex_template=self.tex_template).next_to(p_point, UP+RIGHT, buff=0.2)
        p_dot = Dot(p_point, color=GREEN, radius=0.08)
        
        self.play(Create(p_dot), Write(p_label))
        self.wait(1)
        
        # 提出问题：如何求P点的切线斜率？
        question = Tex("问题：如何求点$P$处的切线斜率？", fontsize=30, color=ORANGE, tex_template=self.tex_template)
        question.to_edge(UP, buff=0.5)
        
        self.play(FadeIn(question))
        self.wait(2)
        
        # ---------------------- 第二部分：平均变化率（割线斜率） ----------------------
        # 移除问题，引入割线
        self.play(FadeOut(question))
        
        secant_title = Tex("第一步：平均变化率（割线斜率）", fontsize=32, color=PURPLE, tex_template=self.tex_template)
        secant_title.to_edge(UP, buff=0.5)
        
        self.play(FadeIn(secant_title))
        
        # 取动点Q(x, x²)，初始x=2
        x0 = 1
        x1 = 2
        q_point = axes.coords_to_point(x1, x1**2)
        q_label = Tex(f"$Q({x1},{x1^2})$", tex_template=self.tex_template).next_to(q_point, UP+RIGHT, buff=0.2)
        q_dot = Dot(q_point, color=BLUE, radius=0.08)
        
        # 绘制割线PQ
        secant_line = Line(p_point, q_point, color=BLUE, stroke_width=3)
        secant_label = Tex("割线$PQ$", tex_template=self.tex_template).next_to(secant_line, UP, buff=0.2)
        
        self.play(Create(q_dot), Write(q_label))
        self.play(Create(secant_line), Write(secant_label))
        self.wait(1)
        
        # 推导平均变化率公式
        avg_rate_formula1 = Tex(
            "平均变化率 = $\\frac{\\Delta y}{\\Delta x} = \\frac{f(x) - f(x_0)}{x - x_0}$",
            fontsize=30, tex_template=self.tex_template
        )
        avg_rate_formula2 = Tex(
            "当$x_0=1, f(x)=x^2$时：$\\frac{f(x) - f(1)}{x - 1} = \\frac{x^2 - 1}{x - 1}$",
            fontsize=28, tex_template=self.tex_template
        )
        avg_rate_formula3 = Tex(
            "$= \\frac{(x-1)(x+1)}{x-1} = x + 1$（$x \\neq 1$）",
            fontsize=28, tex_template=self.tex_template
        )
        
        formula_group = VGroup(avg_rate_formula1, avg_rate_formula2, avg_rate_formula3)
        formula_group.arrange(DOWN, buff=0.3).to_edge(DOWN, buff=0.5)
        
        self.play(Write(avg_rate_formula1))
        self.wait(1)
        self.play(Write(avg_rate_formula2))
        self.wait(1)
        self.play(Write(avg_rate_formula3))
        self.wait(2)
        
        # 展示不同x值下的割线变化（Q点逐渐靠近P点）
        self.play(FadeOut(formula_group), FadeOut(secant_label))
        
        # 定义Q点移动的x值序列
        x_values = [1.8, 1.5, 1.2, 1.1, 1.05]
        for x in x_values:
            new_q_point = axes.coords_to_point(x, x**2)
            new_q_label = Tex(f"$Q({x},{x**2:.2f})$", tex_template=self.tex_template).next_to(new_q_point, UP+RIGHT, buff=0.2)
            new_secant_line = Line(p_point, new_q_point, color=BLUE, stroke_width=3)
            
            self.play(
                q_dot.animate.move_to(new_q_point),
                Transform(q_label, new_q_label),
                Transform(secant_line, new_secant_line),
                run_time=1.5
            )
        
        self.wait(2)
        
        # ---------------------- 第三部分：瞬时变化率（切线斜率） ----------------------
        # 移除割线标题，引入瞬时变化率
        self.play(FadeOut(secant_title))
        
        instant_title = Tex("第二步：瞬时变化率（切线斜率）", fontsize=32, color=GREEN, tex_template=self.tex_template)
        instant_title.to_edge(UP, buff=0.5)
        
        self.play(FadeIn(instant_title))
        
        # 动画展示Q点无限逼近P点（x→1）
        self.play(
            q_dot.animate.move_to(p_point),
            q_label.animate.move_to(p_label.get_position() + DOWN+LEFT*0.3),
            secant_line.animate.become(Line(axes.coords_to_point(0.8, 0.64), axes.coords_to_point(1.2, 1.44), color=GREEN, stroke_width=4)),
            run_time=2
        )
        
        # 切线出现
        tangent_line = axes.get_tangent_line_at_point(p_point, color=GREEN, stroke_width=5)
        tangent_label = Tex("切线", tex_template=self.tex_template).next_to(tangent_line, UP+RIGHT, buff=0.3)
        
        self.play(Transform(secant_line, tangent_line), Write(tangent_label))
        self.play(FadeOut(q_dot), FadeOut(q_label))
        self.wait(2)
        
        # 推导瞬时变化率（极限形式）
        limit_formula1 = Tex(
            "当$x \\to x_0$时，平均变化率的极限就是瞬时变化率：",
            fontsize=28, tex_template=self.tex_template
        )
        limit_formula2 = Tex(
            "$f'(x_0) = \\lim_{x \\to x_0} \\frac{f(x) - f(x_0)}{x - x_0}$",
            fontsize=36, color=RED, tex_template=self.tex_template
        )
        limit_formula3 = Tex(
            "或用$\\Delta x = x - x_0$表示：$f'(x_0) = \\lim_{\\Delta x \\to 0} \\frac{f(x_0+\\Delta x) - f(x_0)}{\\Delta x}$",
            fontsize=30, color=RED, tex_template=self.tex_template
        )
        
        limit_group = VGroup(limit_formula1, limit_formula2, limit_formula3)
        limit_group.arrange(DOWN, buff=0.5).to_edge(DOWN, buff=0.5)
        
        self.play(Write(limit_formula1))
        self.wait(1)
        self.play(Write(limit_formula2))
        self.wait(2)
        self.play(Write(limit_formula3))
        self.wait(3)
        
        # ---------------------- 第四部分：定义总结 ----------------------
        self.play(FadeOut(instant_title), FadeOut(limit_group), FadeOut(tangent_label))
        
        final_title = Tex("导数的严格定义", fontsize=36, color=ORANGE, tex_template=self.tex_template)
        final_title.to_edge(UP, buff=0.5)
        
        # 最终定义文本
        definition = VGroup(
            Tex("设函数$y=f(x)$在点$x_0$的某个邻域内有定义，", fontsize=28, tex_template=self.tex_template),
            Tex("若极限$\\lim_{\\Delta x \\to 0} \\frac{f(x_0+\\Delta x) - f(x_0)}{\\Delta x}$存在，", fontsize=28, tex_template=self.tex_template),
            Tex("则称函数$f(x)$在点$x_0$处可导，", fontsize=28, tex_template=self.tex_template),
            Tex("该极限称为函数$f(x)$在点$x_0$处的导数，记为$f'(x_0)$或$y'|_{x=x_0}$。", fontsize=28, tex_template=self.tex_template)
        )
        definition.arrange(DOWN, buff=0.4).center()
        
        # 高亮核心公式
        core_formula = Tex(
            "$f'(x_0) = \\lim_{\\Delta x \\to 0} \\frac{f(x_0+\\Delta x) - f(x_0)}{\\Delta x}$",
            fontsize=38, color=RED, tex_template=self.tex_template
        )
        core_formula.next_to(definition, DOWN, buff=0.8)
        
        self.play(FadeIn(final_title))
        self.play(Write(definition, run_time=3))
        self.play(Create(core_formula), run_time=2)
        self.wait(4)
        
        # 结尾：导数的双重意义
        meaning = Tex(
            "导数的意义：\\quad 几何意义——切线斜率 \\quad 物理意义——瞬时变化率",
            fontsize=30, color=PURPLE, tex_template=self.tex_template
        )
        meaning.to_edge(DOWN, buff=0.5)
        
        self.play(FadeIn(meaning))
        self.wait(3)
        
        # 清理场景
        self.play(
            FadeOut(final_title), FadeOut(definition), FadeOut(core_formula),
            FadeOut(meaning), FadeOut(axes), FadeOut(labels),
            FadeOut(func), FadeOut(func_label), FadeOut(p_dot), FadeOut(p_label),
            FadeOut(tangent_line)
        )
        self.wait(1)

# 运行配置（如果直接运行该文件）
if __name__ == "__main__":
    # 生成高质量动画（可根据需要调整参数）
    config.pixel_height = 1080
    config.pixel_width = 1920
    config.frame_rate = 30
    config.renderer = "cairo"  # 或"opengl"（根据安装环境选择）
    
    scene = DerivativeDefinition()
    scene.render()