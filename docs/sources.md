# 来源与编写说明

## 本地课程主线

题库的理论顺序以本地 6 份《现代控制理论》课件为主，共 697 页。公开仓库只保存独立编写的摘要问答与页码映射，不包含课件 PDF 或整页转录。

- 第 1 章：绪论；
- 第 2 章：状态空间描述、建模、状态方程求解、离散系统；
- 第 3 章：能控性、能观性、结构分解、最小实现；
- 第 4 章：Lyapunov 稳定性、二次型、连续与离散 Lyapunov 方程；
- 第 5 章：状态反馈、极点配置、观测器、分离原理；
- 第 6 章：变分法、Hamiltonian、最小值原理、LQR 与 Riccati 方程。

仓库中的 `notes/course_extraction_report.md` 给出关键词到课件页码的可复核映射。

## 公开面经与题目线索

面经只用来判断企业如何发问，不作为数学结论的唯一依据。题目经过归并和重写，不声称精确频率。

- [控制算法实习/校招面经：KF、能控能观、状态空间、LQR、MPC、离散化](https://www.nowcoder.com/discuss/688139902134816768?sourceSSR=dynamic)
- [控制算法面经：Kalman 实现与 PID/LQR/MPC 对比](https://www.nowcoder.com/discuss/668487538117554176)
- [自动驾驶秋招记录：PID、LQR、MPC 与模型状态选择](https://leetcode.cn/discuss/post/3431111/)
- [PNC 面经：LQR 项目追问与基础编程](https://www.nowcoder.com/feed/main/detail/ec0e2a7ba7094db78a98355107ab3053)
- [车辆/控制面经：LQR 代价、线性化、稳定性与字符串机考](https://www.nowcoder.com/discuss/386941830439481344)
- [EE6203 Computer Control System 复习资源](https://github.com/freshman2233/EE6203-Computer-Control-System)
- [State Space Control Systems 试题与解答](https://www.syscop.de/files/2019ss/sscs/SSCS_ss2019_Exam_solution.pdf)

## 公式与数值实现核验

- [MathWorks：State-Space Control Design](https://www.mathworks.com/help/control/state-space-control-design.html)
- [MathWorks：Pole Placement](https://www.mathworks.com/help/control/getstart/pole-placement.html)
- [MathWorks：LQR](https://www.mathworks.com/help/control/ref/lti.lqr.html)
- [MathWorks：Controllability and Observability Gramians](https://www.mathworks.com/help/control/ref/statespacemodel.gram.html)
- [SciPy：连续系统离散化 `cont2discrete`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.cont2discrete.html)
- [SciPy：矩阵指数 `expm`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.expm.html)
- [SciPy：连续代数 Riccati 方程](https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.solve_continuous_are.html)
- [Python Control Systems Library](https://python-control.readthedocs.io/en/stable/functions.html)

## 标签如何理解

- **课件**：理论主线能在本地课件相应章节找到；
- **面经/多源面经**：公开面经出现过相同主题，经本站重写；
- **机考设计**：把理论点改造成可独立实现和测试的编程任务；
- **工程补充**：课件之外，为部署、数值稳定或调试补充的内容。

若发现公式、页码或链接问题，欢迎在 GitHub Issues 中指出。
