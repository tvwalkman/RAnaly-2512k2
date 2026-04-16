# 第3章：函数的基本性质 - 数学定理

## 定义 3.1：一致连续性
设函数 $ f: E \subseteq \mathbb{R} 	\to \mathbb{R} $，如果对于任意的 $ \varepsilon > 0 $，存在 $ \delta > 0 $，使得对于所有的 $ x, y \in E $，只要 $ |x - y| < \delta $，就有 $ |f(x) - f(y)| < \varepsilon $，则称 $ f $ 在 $ E $ 上**一致连续**。

符号表示：
$ f \in UCC(E) \iff \forall \varepsilon > 0, \exists \delta > 0, \forall x, y \in E, |x - y| < \delta \implies |f(x) - f(y)| < \varepsilon $

## 定理 3.2：介值定理 (Intermediate Value Theorem)
设函数 $ f: [a, b] 	\to \mathbb{R} $ 在闭区间 $ [a, b] $ 上连续，且 $ f(a) = f(b) $。对于任意介于 $ f(a) $ 和 $ f(b) $ 之间的实数 $ c $，存在 $ \xi \in (a, b) $，使得 $ f(\xi) = c $。

特殊情况（零点定理）：若 $ f(a) \cdot f(b) < 0 $，则存在 $ \xi \in (a, b) $，使得 $ f(\xi) = 0 $。

## 定理 3.3：一致连续性与连续性的关系
1. 若函数 $ f $ 在区间 $ E $ 上一致连续，则 $ f $ 在 $ E $ 上连续。
2. 若函数 $ f $ 在闭区间 $ [a, b] $ 上连续，则 $ f $ 在 $ [a, b] $ 上一致连续（康托尔定理）。

## 定理 3.4：罗尔定理 (Rolle's Theorem)
设函数 $ f: [a, b] 	\to \mathbb{R} $ 满足：
1. 在闭区间 $ [a, b] $ 上连续；
2. 在开区间 $ (a, b) $ 内可导；
3. $ f(a) = f(b) $。

则存在 $ \xi \in (a, b) $，使得 $ f'(\xi) = 0 $。

## 定义 3.5：函数的有界性
设函数 $ f: E \subseteq \mathbb{R} 	\to \mathbb{R} $，如果存在常数 $ M > 0 $，使得对于所有的 $ x \in E $，都有 $ |f(x)| \leq M $，则称 $ f $ 在 $ E $ 上**有界**。

## 定理 3.6：闭区间上连续函数的有界性
设函数 $ f: [a, b] 	o \mathbb{R} $ 在闭区间 $ [a, b] $ 上连续，则 $ f $ 在 $ [a, b] $ 上有界。

## 定理 3.7：闭区间上连续函数的最值性
设函数 $ f: [a, b] 	\to \mathbb{R} $ 在闭区间 $ [a, b] $ 上连续，则 $ f $ 在 $ [a, b] $ 上取得最大值和最小值，即存在 $ x_1, x_2 \in [a, b] $，使得对于所有的 $ x \in [a, b] $，都有 $ f(x_1) \leq f(x) \leq f(x_2) $。

# 补充
## THM 3.2 on book (3.3 IVT):
Suppose  $f$  is  continuous on  $[a,  b]$, 
$c \in \mathbb R^1$,  $f(a)  <  c$,  and  $f(b)  >c$. 
Then  there  is  at  least  one  number  $x_0$ on  $[a,  b]$  such  that 
$$f(x_0 )  =  c$$

## THM 3.4 on book (4.11 Rolle THM):
Suppose  that  f is  continuous  on  the  closed  interval $I= \{x:  a \leq x \leq b\}$,  and  that f  has  a derivative  at each  point  of $I_1 = \{x:  a< x  < b\}$. If $f(a) =f(b)= 0$,  then  there  is  a  number  $x_0 \in  I_1$ such  that 
$$f'(x_0 ) =  0$$

## THM 3.8： 均值定理（4.12 Mean Value Theorem）：
Suppose that f is continuous on the closed 
interval  $I= \{x:  a \leq x \leq b\}$  and  that f has  a derivative  at each  point  of $I_1  = \{x:  a< X< b\}$.  Then there exists a number $\xi \in  I_1$  such  that
$$f'(\xi) = \cfrac{f(b)-f(a)}{b-a}$$

## THM 3.9: 均值定理 (4.14 Generalized  Mean-value Theorem)
Suppose  that  $f$ and  $F$  are 
continuous  functions  defined  on  $I= \{x:  a\leq x\leq b\}$. Suppose  that  $f'$  and  $F'$ exist  on  $I_1 =  \{x:  a< x  < b\}$,  the  interior  of $I$,  and  that  $F'(x) \neq 0 \  for\  x  \in I_1$ .
Then 
(i) $F(b)  - F(a)  =1= 0$,  and 
(ii) there  is  a number  $\xi \in  I 1$  such  that 
$$\cfrac{f(b)-f(a)}{F(b)-F(a)} = \cfrac{f'(\xi)}{F'(\xi)}$$

## THM 3.10: 洛必达法则 (4.15  L'Hopital's rule for  0/0).  
Suppose  that  $f$  and  $F$  are  continuous functions on $I  = { x:  a <  x  <  b}$ and that $f'$ and $F'$ exist on $I$ with $F'  \neq 0$ on $I$.  If 
$$\lim_{x\to a^+} f(x) = \lim_{x\to a^+} F(x) \ \ and \ \lim_{x\to a^+}\cfrac{f'(x)}{F'(x)}=L$$
then
$$\lim_{x\to a^+} \cfrac{f(x)}{F(x)} = L$$