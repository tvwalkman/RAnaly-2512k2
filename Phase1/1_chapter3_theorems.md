# 第3章：函数的基本性质 - 数学定理

## 定义 3.1：一致连续性
设函数 \( f: E \subseteq \mathbb{R} 	o \mathbb{R} \)，如果对于任意的 \( \varepsilon > 0 \)，存在 \( \delta > 0 \)，使得对于所有的 \( x, y \in E \)，只要 \( |x - y| < \delta \)，就有 \( |f(x) - f(y)| < \varepsilon \)，则称 \( f \) 在 \( E \) 上**一致连续**。

符号表示：
\[ f \in UCC(E) \iff \forall \varepsilon > 0, \exists \delta > 0, \forall x, y \in E, |x - y| < \delta \implies |f(x) - f(y)| < \varepsilon \]

## 定理 3.1：介值定理 (Intermediate Value Theorem)
设函数 \( f: [a, b] 	o \mathbb{R} \) 在闭区间 \( [a, b] \) 上连续，且 \( f(a) 
eq f(b) \)。对于任意介于 \( f(a) \) 和 \( f(b) \) 之间的实数 \( c \)，存在 \( \xi \in (a, b) \)，使得 \( f(\xi) = c \)。

特殊情况（零点定理）：若 \( f(a) \cdot f(b) < 0 \)，则存在 \( \xi \in (a, b) \)，使得 \( f(\xi) = 0 \)。

## 定理 3.2：一致连续性与连续性的关系
1. 若函数 \( f \) 在区间 \( E \) 上一致连续，则 \( f \) 在 \( E \) 上连续。
2. 若函数 \( f \) 在闭区间 \( [a, b] \) 上连续，则 \( f \) 在 \( [a, b] \) 上一致连续（康托尔定理）。

## 定理 3.3：罗尔定理 (Rolle's Theorem)
设函数 \( f: [a, b] 	o \mathbb{R} \) 满足：
1. 在闭区间 \( [a, b] \) 上连续；
2. 在开区间 \( (a, b) \) 内可导；
3. \( f(a) = f(b) \)。

则存在 \( \xi \in (a, b) \)，使得 \( f'(\xi) = 0 \)。

## 定义 3.2：函数的有界性
设函数 \( f: E \subseteq \mathbb{R} 	o \mathbb{R} \)，如果存在常数 \( M > 0 \)，使得对于所有的 \( x \in E \)，都有 \( |f(x)| \leq M \)，则称 \( f \) 在 \( E \) 上**有界**。

## 定理 3.4：闭区间上连续函数的有界性
设函数 \( f: [a, b] 	o \mathbb{R} \) 在闭区间 \( [a, b] \) 上连续，则 \( f \) 在 \( [a, b] \) 上有界。

## 定理 3.5：闭区间上连续函数的最值性
设函数 \( f: [a, b] 	o \mathbb{R} \) 在闭区间 \( [a, b] \) 上连续，则 \( f \) 在 \( [a, b] \) 上取得最大值和最小值，即存在 \( x_1, x_2 \in [a, b] \)，使得对于所有的 \( x \in [a, b] \)，都有 \( f(x_1) \leq f(x) \leq f(x_2) \)。
