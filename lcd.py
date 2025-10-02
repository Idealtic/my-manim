from manim import *
from manim_slides import Slide
from MF_Tools import *
config.frame_height = 9
config.frame_width = 16
config.pixel_height = 1080
config.pixel_width = 1920
class lcd(Slide):
    def construct(self):
        self.next_section()
        textemp = TexTemplate(tex_compiler="xelatex", output_format='.xdv',)
        textemp.add_to_preamble(r"\def\familytype{rm}\usepackage{fontspec}\usepackage{polyglossia}\setmainlanguage{vietnamese}\usepackage{physics}")
        Tex.set_default(tex_template = textemp, tex_environment = "minipage", font_size=40)
        MathTex.set_default(font_size=50)

        ax = Axes(
            x_range=[0,6],
            y_range=[0,6],
            tips = True
        ).scale(0.7).shift(UP *2)
        label_O = MathTex("O").next_to(ax.c2p(0,0), DL, buff = 0.1)
        dot_O = Dot(ax.c2p(0,0))
        label_x = MathTex(r"x").next_to(ax.x_axis.get_end())
        label_y = MathTex(r"y").next_to(ax.y_axis.get_end())
        label_a = MathTex("a").next_to(ax.c2p(1,0), DOWN)
        dot_a = Dot(ax.c2p(1,0))
        label_b = MathTex("b").next_to(ax.c2p(4,0), DOWN)
        dot_b = Dot(ax.c2p(4,0))
        label_xi = MathTex(r"\xi_i").next_to(ax.c2p(2,0), UP + RIGHT)
        label_x11 = MathTex(r"x_{i-1}").next_to(ax.c2p(2,0), DOWN)
        label_x22 = MathTex(r"x_i").next_to(ax.c2p(3,0), DOWN)
        dot_xi = Dot(ax.c2p(2,0))
        dot_x22 = Dot(ax.c2p(3,0))
        curve = ax.plot(lambda x: x**3-9*x**2+24*x-14, x_range=[0.8,5], color=BLUE)
        line1 = ax.get_vertical_line(ax.input_to_graph_point(1, curve))
        line2 = ax.get_vertical_line(ax.input_to_graph_point(4, curve))
        riemannarea = ax.get_riemann_rectangles(curve, x_range=[1,4], dx = 1, color=RED, fill_opacity = 0.5)
        area = ax.get_area(curve, [1,4], color = RED, fill_opacity = 0.5)

        t1 = Tex(r"{9cm}Chia đoạn \(\left[a,b\right]\) thành \(n\) đoạn nhỏ:").next_to(ax, DOWN *5)
        t2 = MathTex(r"x_0=a<x_1<x_2<...<x_n=b").next_to(t1, DOWN).set_color(YELLOW)
        sum = MathTex(r"S\approx\sum_{i=1}^{3}f(\xi_i)\Delta_i").next_to(ax, DOWN *5)

        self.play(Create(ax), Create(curve), Write(label_O), Write(label_x), Write(label_y), Create(dot_O))
        self.play(Write(label_a), Create(dot_a), Write(label_b), Create(dot_b), Create(line1), Create(line2))
        self.play(FadeIn(area))
        self.next_slide()
        self.play(Write(t1))
        self.play(Write(t2))
        self.play(FadeOut(area))
        self.play(Create(dot_xi), Write(label_x11), Create(dot_x22), Write(label_x22))
        self.play(FadeOut(t2), FadeOut(t1))
        self.play(Create(riemannarea), Write(sum))
        vbrace = BraceLabel(obj=riemannarea[1],brace_direction=LEFT,text=r"f(\xi_i)")
        hbrace = BraceLabel(obj=riemannarea[1],brace_direction=DOWN,text=r"\Delta_i")
        self.play(FadeOut(label_x22), FadeOut(label_x11), FadeOut(dot_x22))
        self.play(Write(label_xi), Create(vbrace),Create(hbrace))
        self.next_slide()
        self.play(FadeOut(label_xi), FadeOut(dot_xi), FadeOut(vbrace), FadeOut(hbrace))
        for n in range(1,7):
            riemannareanew = ax.get_riemann_rectangles(curve, x_range=[1,4], dx = 1/(2*n), color=RED, fill_opacity=0.5)
            sumnew = MathTex(rf"S\approx\sum_{{i=1}}^{{{6*n}}}f(\xi_i)\Delta_i").next_to(ax, DOWN *5)
            self.play(Transform(sum, sumnew),Transform(riemannarea, riemannareanew))
        integral = MathTex(r"S=\sum_{i=1}^{+\infty}f(\xi_i)\Delta_i = \int\limits_{a}^{b}f(x)\,\mathrm{d}x").next_to(ax, DOWN *5)
        box2 = SurroundingRectangle(integral, color = YELLOW, buff = 0.2)
        self.play(Transform(riemannarea, area), Transform(sum, integral))
        self.play(Create(box2))
        self.next_slide()

        x1 = Dot(ax.c2p(1.4,0))
        x2 = Dot(ax.c2p(2,0))
        x3 = Dot(ax.c2p(3.6,0))
        label_x1 = MathTex(r"x_1").next_to(x1, DOWN)
        label_x2 = MathTex(r"x_2").next_to(x2, DOWN)
        label_x3 = MathTex(r"x_3").next_to(x3, DOWN)
        t3 = MathTex(r"\int\limits_a^b f(x)\,\mathrm{d}x=F(b)-F(a)").next_to(ax, DOWN *5)

        self.play(Create(x1), Create(x2), Create(x3), Write(label_x1), Write(label_x2), Write(label_x3))
        self.next_slide()
        self.play(FadeOut(VGroup(x1, x2, x3, label_x1, label_x2, label_x3)))
        self.next_slide()
        self.play(TransformByGlyphMap(sum, t3, (ir(0,15), []), ([], ir(9,18))))
        self.next_slide()
        self.play(FadeOut(VGroup(t3, box2, ax, curve, label_O, label_x, label_y, dot_O, dot_a, dot_b, label_a, label_b, riemannarea, line1, line2)))
        self.next_slide()
        self.next_section()

        t4 = Tex(r"{8cm}2) Một số tính chất của tích phân xác định", color = YELLOW).to_corner(UL, buff=0.3)
        t5 = Tex(r"{8cm}Cho \(f,g\) là 2 hàm khả tích trên \([a,b]\):").next_to(t4, DOWN, aligned_edge=LEFT, buff=0.1)
        t6 = MathTex(r"\int\limits_a^b [\alpha f(x) + \beta g(x)]\,\mathrm{d}x = \alpha\int\limits_a^b f(x)\,\mathrm{d}x + \beta\int\limits_a^b g(x)\,\mathrm{d}x").next_to(t5, DOWN, aligned_edge=LEFT, buff=0.1)
        t7 = MathTex(r"\int\limits_a^b f(x)\,\mathrm{d}x=\int\limits_a^c f(x)\,\mathrm{d}x+ \int\limits_c^b f(x)\,\mathrm{d}x").next_to(t6, DOWN, aligned_edge=LEFT, buff=0.1)
        t8 = MathTex(r"f(x) \geqslant 0\,\forall x \in [a,b] \Rightarrow \int\limits_a^b f(x)\,\mathrm{d}x \geqslant 0").next_to(t5, DOWN, aligned_edge=LEFT, buff=0.1)
        t9 = MathTex(r"\left|\int\limits_a^b f(x)\,\mathrm{d}x\right| \leqslant \int\limits_a^b f(x)\,\mathrm{d}x ").next_to(t8, DOWN, aligned_edge=LEFT, buff=0.1)
        t10 = MathTex(r"m \leqslant f(x) \leqslant M \,\forall x \in [a,b] \Rightarrow m(b-a) \leqslant \int\limits_a^b f(x)\,\mathrm{d}x \leqslant M(b-a)").next_to(t9, DOWN, aligned_edge=LEFT, buff=0.1)

        self.play(Write(t4))
        self.play(Write(t5))
        self.play(Write(t6))
        self.play(Write(t7))
        self.next_slide()
        self.play(FadeOut(VGroup(t6, t7)))
        self.play(Write(t8))
        self.play(Write(t9))
        self.play(Write(t10))
        self.next_slide()
        self.play(FadeOut(VGroup(t8, t9, t10)))
        self.next_section()

        t11 = Tex(r"{13cm}Định lý trung bình thứ nhất", color = BLUE).next_to(t5, DOWN, aligned_edge=LEFT, buff=0.1)
        t12 = Tex(r"{13cm}Giả sử \(f(x)\) liên tục trên \([a,b]\), khi đó \(\exists c \in [a,b]\) sao cho:").next_to(t11, DOWN, aligned_edge=LEFT, buff=0.1)
        t13 = MathTex(r"\int\limits_a^b f(x)\,\mathrm{d}x=f(c)(b-a)").next_to(t12, DOWN).shift(RIGHT *2)
        t14 = Tex(r"{13cm}Định lý trung bình thứ hai", color = BLUE).next_to(t12, DOWN *25, aligned_edge=LEFT, buff=0.1)
        t15 = Tex(r"{13cm}\(f(x)\) liên tục trên \([a,b]\), \(g(x)\) không đổi dấu trên \([a,b]\) và \(f(x)g(x)\) khả tích trên \([a,b]\). Khi đó \(\exists c \in [a,b]\) sao cho:").next_to(t14, DOWN, aligned_edge=LEFT, buff=0.1)
        t16 = MathTex(r"\int\limits_a^b f(x)g(x)\,\mathrm{d}x = f(c)\int\limits_a^b g(x)\,\mathrm{d}x").next_to(t15, DOWN)

        self.play(Write(t11))
        self.play(Write(t12))
        self.play(Write(t13))
        self.play(Write(t14))
        self.play(Write(t15))
        self.play(Write(t16))
        self.next_slide()
        self.play(FadeOut(VGroup(t4, t5, t11, t12, t13, t14, t15, t16)))
        self.next_section()

        t17 = Tex(r"{8cm}3) Cách tính tích phân xác định", color = YELLOW).to_corner(UL, buff=0.3)
        t18 = Tex(r"{13cm}Đổi biến \(x=\varphi(t)\)", color = BLUE).next_to(t17, DOWN, aligned_edge=LEFT, buff=0.1)
        t19 = MathTex(r"\int\limits_a^b f(x)\,\mathrm{d}x = \int\limits_\alpha^\beta f[\varphi(t)]\varphi'(t)\,\mathrm{d}t").next_to(t18, DOWN, aligned_edge=LEFT, buff=0.1)
        t20 = Tex(r"{14cm}Đổi biến \(t=\varphi(x)\)", color = BLUE).next_to(t19, DOWN, aligned_edge=LEFT, buff=0.1)
        t21 = MathTex(r"\int\limits_a^b f[\varphi(x)]\varphi'(x)\,\mathrm{d}x=\int\limits_{\varphi(a)}^{\varphi(b)} f(t)\,\mathrm{d}t").next_to(t20, DOWN, aligned_edge=LEFT, buff=0.1)
        t22 = Tex(r"{14cm}Tích phân từng phần", color = BLUE).next_to(t21, DOWN, aligned_edge=LEFT, buff=0.1)
        t23 = MathTex(r"\int\limits_a^b f(x)\,\mathrm{d}[g(x)]=f(x)g(x)\Big|_a^b-\int\limits_a^b g(x)\,\mathrm{d}[f(x)]").next_to(t22, DOWN, aligned_edge=LEFT, buff=0.1)

        self.play(Write(t17))
        self.play(Write(t18))
        self.play(Write(t19))
        self.play(Write(t20))
        self.play(Write(t21))
        self.play(Write(t22))
        self.play(Write(t23))
        self.next_slide()
        self.play(FadeOut(VGroup(t17, t18, t19, t20, t21, t22, t23)))
        self.next_section()

        t24 = Tex(r"{8cm}4) Ứng dụng của tích phân xác định", color = YELLOW).to_corner(UL, buff=0.3)
        t25 = Tex(r"{14cm}Tính diện tích hình phẳng", color = BLUE).next_to(t24, DOWN, aligned_edge=LEFT, buff=0.1)
        t26 = MathTex(r"S=\int\limits_a^b \left|f(x)-g(x)\right|\,\mathrm{d}x").next_to(t25, DOWN, aligned_edge=LEFT, buff=0.1)
        ax2 = Axes(
            x_range=[0,5],
            y_range=[0,5],
            tips = True
        ).scale(0.6).to_edge(RIGHT).shift(UP)
        label_O2 = MathTex("O").next_to(ax2.c2p(0,0), DL, buff = 0.1)
        dot_O2 = Dot(ax2.c2p(0,0))
        label_x2 = MathTex(r"x").next_to(ax2.x_axis.get_end())
        label_y2 = MathTex(r"y").next_to(ax2.y_axis.get_end())
        label_a2 = MathTex("a").next_to(ax2.c2p(1,0), DOWN)
        dot_a2 = Dot(ax2.c2p(1,0))
        label_b2 = MathTex("b").next_to(ax2.c2p(3,0), DOWN)
        dot_b2 = Dot(ax2.c2p(3,0))
        curve2 = ax2.plot(lambda x: x**3-9*x**2+24*x-14, x_range=[0.8,5], color=BLUE)
        curve3 = ax2.plot(lambda x: x**2-3*x+4, x_range=[0,3.5], color=GREEN)
        line12 = ax2.get_vertical_line(ax.input_to_graph_point(1, curve2))
        line22 = ax2.get_vertical_line(ax.input_to_graph_point(3, curve2))
        area2 = ax2.get_area(curve2, [1,3], color = RED, fill_opacity = 0.5, bounded_graph = curve3)
        area21 = ax2.get_area(curve2, [1,3], color = RED, fill_opacity = 0.5)
        extra1 = Tex(r"{14cm}\(\begin{cases} a \leqslant x \leqslant b \\ y=f(x) \\ y=g(x) \\ f,g \,\text{liên tục trên} \, [a,b] \end{cases}\)").next_to(ax, DOWN *5).shift(RIGHT *5)
        extra2 = Tex(r"{14cm}\(\begin{cases} c \leqslant y \leqslant d \\ x=\varphi(y) \\ x=\psi(y) \\ \varphi,\psi \,\text{liên tục trên} \, [c,d] \end{cases}\)").next_to(ax, DOWN *5).shift(RIGHT *5)
        extra3 = Tex(r"{14cm}\(\begin{cases} a \leqslant x \leqslant b \\ y=0 \\ \begin{cases} x=\varphi(t) \\ y=\psi(t) \end{cases} \end{cases}\)").next_to(ax, DOWN *5).shift(RIGHT *5)
        t27 = MathTex(r"S=\int\limits_c^d \left|\varphi(y)-\psi(y)\right|\,\mathrm{d}y").next_to(t26, DOWN, aligned_edge=LEFT, buff=0.1)
        curve4 = ax2.plot_parametric_curve(
            lambda t: np.array(
                [
                    t**3-9*t**2+24*t-15,
                    t,
                    0,
                ]
            ),
            t_range = [1,3],
            color = BLUE
        )
        curve5 = ax2.plot_parametric_curve(
            lambda t: np.array(
                [
                    t**2-3*t+3,
                    t,
                    0,
                ]
            ),
            t_range = [1,3],
            color = GREEN
        )
        line32 = ax2.get_horizontal_line(ax.input_to_graph_point(1, curve4))
        line42 = ax2.get_horizontal_line(ax.input_to_graph_point(3, curve4))
        dot_c2 = Dot(ax2.c2p(0,1))
        label_c2 = MathTex("c").next_to(ax2.c2p(0,1), LEFT)
        dot_d2 = Dot(ax2.c2p(0,1))
        label_d2 = MathTex("d").next_to(ax2.c2p(0,3), LEFT)
        t28 = MathTex(r"S=\int\limits_{t_1}^{t_2} \left|\psi(t)\varphi'(t)\right|\,\mathrm{d}t").next_to(t27, DOWN, aligned_edge=LEFT, buff=0.1)

        self.play(Write(t24))
        self.next_slide()
        self.play(Write(t25))
        self.play(Create(ax2), Create(curve2), Create(curve3), Write(label_O2), Write(label_x2), Write(label_y2), Create(dot_O2))
        self.play(Write(label_a2), Create(dot_a2), Write(label_b2), Create(dot_b2), Create(line12), Create(line22))
        self.play(FadeIn(area2))
        self.play(Write(extra1))
        self.next_slide()
        self.play(Write(t26))
        self.next_slide()
        self.play(FadeOut(curve2, curve3, label_a2, dot_a2, label_b2, dot_b2, area2, line12, line22))
        self.play(Create(curve4), Create(curve5), Create(VGroup(dot_c2, label_c2, dot_d2, label_d2, line32, line42)))
        self.play(ReplacementTransform(extra1, extra2))
        self.next_slide()
        self.play(Write(t27))
        self.next_slide()
        self.play(FadeOut(VGroup(curve4, curve5, dot_c2, label_c2, dot_d2, label_d2, line32, line42)))
        self.play(Create(curve2), Write(label_a2), Create(dot_a2), Write(label_b2), Create(dot_b2), Create(line12), Create(line22))
        self.play(FadeIn(area21))
        self.play(ReplacementTransform(extra2, extra3))
        self.next_slide()
        self.play(Write(t28))
        self.next_slide()

        polar_plane = PolarPlane().scale(0.6).to_edge(RIGHT).shift(UP)
        polar_func = lambda theta: 1+np.cos(theta)
        polar_graph = polar_plane.plot_polar_graph(polar_func, [0, 2 * PI], color=ORANGE)
        extra4 = Tex(r"{14cm}\(\begin{cases} \varphi = \alpha \\ \varphi = \beta \\ r=r(\varphi) \end{cases}\)").move_to(extra3)
        t29 = MathTex(r"S=\frac{1}{2}\int\limits_{\alpha}^{\beta} r^2(\varphi)\,\mathrm{d}\varphi").next_to(t28, DOWN, aligned_edge=LEFT, buff=0.1).shift(UP *0.2)

        self.play(FadeOut(curve2, label_a2, dot_a2, label_b2, dot_b2, area21, line12, line22, ax2, label_O2, dot_O2, label_x2, label_y2))
        self.play(Create(polar_plane), Create(polar_graph))
        self.play(ReplacementTransform(extra3, extra4))
        self.next_slide()
        self.play(Write(t29))
        self.next_slide()
        self.play(FadeOut(VGroup(polar_plane, polar_graph, t26, t27, t28, t29, extra4, t25)))
        self.next_section()

        t30 = Tex(r"{14cm}Tính độ dài đường cong ", color = BLUE).next_to(t24, DOWN, aligned_edge=LEFT, buff=0.1)
        t31 = MathTex(r"l = \int\limits_a^b \sqrt{1+[f'(x)]^2}\,\mathrm{d}x").next_to(t30, DOWN, aligned_edge=LEFT, buff=0.1)
        t32 = MathTex(r"l = \int\limits_{t_1}^{t_2} \sqrt{[x'(t)]^2+[y'(t)]^2}\,\mathrm{d}t").next_to(t31, DOWN, aligned_edge=LEFT, buff=0.1)
        t33 = MathTex(r"l = \int\limits_{\alpha}^{\beta} \sqrt{[r(\varphi)]^2+[r'(\varphi)]^2}\,\mathrm{d}t").next_to(t32, DOWN, aligned_edge=LEFT, buff=0.1)
        extra5 = Tex(r"{14cm}\(\begin{cases} y=f(x) \\ a \leqslant x \leqslant b \\ f'(x) \, \text{liên tục} \end{cases}\)").next_to(t31).shift(RIGHT *5)
        extra6 = Tex(r"{14cm}\(\begin{cases} x=x(t) \\ y=y(t) \\ t_1 \leqslant t \leqslant t_2 \\ x'(t), y'(t) \, \text{liên tục} \\ x'^2(t) + y'^2(t)>0 \, \forall t \in [t_1, t_2] \end{cases}\)").next_to(extra5, DOWN)
        extra7 = Tex(r"{14cm}\(\begin{cases} r=r(\varphi) \\ \alpha \leqslant \varphi \leqslant \beta \\ r'(\varphi) \, \text{liên tục} \end{cases}\)").next_to(extra6, DOWN)

        self.play(Write(t30))
        self.play(Write(t31))
        self.play(Write(extra5))
        self.next_slide()
        self.play(Write(t32))
        self.play(Write(extra6))
        self.next_slide()
        self.play(Write(t33))
        self.play(Write(extra7))
        self.next_slide()
        self.play(FadeOut(t30, t31, t32, t33, extra5, extra6, extra7))
        self.next_section()

        t34 = Tex(r"{13cm}Tính thể tích vật thể ", color = BLUE).next_to(t24, DOWN, aligned_edge=LEFT, buff=0.1)
        t35 = Tex(r"{13cm}Cắt 1 vật thể bởi 2 mặt phẳng \(x=a\) và \(x=b\). Diện tích \(S\) của thiết diện của vật thể khi cắt bởi mặt phẳng \(x=x_0\) là \(S(x_0)\), và \(S(x)\) là hàm số xác định, khả tích trên \([a,b]\)").next_to(t34, DOWN, aligned_edge=LEFT, buff=0.1)
        t36 = MathTex(r"V=\int\limits_a^b S(x)\,\mathrm{d}x").next_to(t35, DOWN)
        t37 = Tex(r"{13cm}Nếu vật thể là vật tròn xoay thu được khi quay hình thang cong \(\begin{cases} a \leqslant x \leqslant b \\ y=0 \\ y=f(x) \end{cases}\) quanh \(Ox\) thì: ").next_to(t35, DOWN *15, aligned_edge=LEFT, buff=0.1)
        t38 = MathTex(r"V=\pi\int\limits_a^b f^2(x)\,\mathrm{d}x").next_to(t37, DOWN)

        self.play(Write(t34))
        self.play(Write(t35))
        self.play(Write(t36))
        self.next_slide()
        self.play(Write(t37))
        self.play(Write(t38))
        self.next_slide()
        self.play(FadeOut(t34, t35, t36, t37, t38))
        self.next_section()

        t39 = Tex(r"{13cm}Tính diện tích mặt tròn xoay ", color = BLUE).next_to(t24, DOWN, aligned_edge=LEFT, buff=0.1)
        t40 = Tex(r"{13cm}Quay hình thang cong \(\begin{cases} a \leqslant x \leqslant b \\ y=f(x) \end{cases}\) quanh trục \(Ox\) ta được 1 vật thể tròn xoay có diện tích xung quanh là:").next_to(t39, DOWN, aligned_edge=LEFT, buff=0.1)
        t41 = MathTex(r"S= 2\pi\int\limits_a^b \left|f(x)\right|\sqrt{1+[f'(x)]^2}\,\mathrm{d}x").next_to(t40, DOWN)

        self.play(Write(t39))
        self.play(Write(t40))
        self.play(Write(t41))
        self.wait()